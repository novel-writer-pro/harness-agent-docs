# 10. Native Python Agent Runtime

这一章专门讲一件事：

`不用成熟框架，只用原生 API + 你们自己的代码，怎样用 Python 开发一个可用的 harness agent runtime。`

这里的“原生”不是完全不用第三方库，而是：

- 不依赖 LangChain / LangGraph 作为核心 runtime
- 不依赖 LlamaIndex 作为核心知识编排层
- 不依赖成熟 agent framework 作为主抽象

你们可以使用：

- `openai` / `anthropic` 之类官方 SDK
- `pydantic`
- `fastapi`
- `sqlalchemy`
- 向量库客户端
- 图数据库客户端

但核心抽象和控制流由你们自己写。

## 10.1 推荐技术栈

### 最小技术栈

- Python 3.11+
- FastAPI
- Pydantic v2
- SQLite 或 PostgreSQL
- Redis 可选
- 官方模型 SDK
- 日志库

### 为什么这样选

#### Python 3.11+

- async 更成熟
- typing 更好
- 生态完整

#### FastAPI

- 方便暴露 run / trace / eval API
- 与 Pydantic 配合好

#### Pydantic

- 非常适合定义：
  - tool schema
  - skill input/output schema
  - run state schema
  - artifact schema

#### SQLite / PostgreSQL

- 保存 run
- 保存 event
- 保存 artifact metadata
- 保存 skill/tool registry

#### Redis

适合：

- task queue
- cache
- lightweight locks

## 10.2 先定义核心对象

原生开发时，最关键的是先把抽象定住。

### AgentSpec

表示一个 agent 的静态定义。

建议字段：

```python
from pydantic import BaseModel, Field
from typing import Any


class AgentSpec(BaseModel):
    id: str
    name: str
    model: str
    system_prompt: str
    skills: list[str] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    max_steps: int = 20
    max_cost_usd: float = 2.0
    policies: dict[str, Any] = Field(default_factory=dict)
```

### Run

表示一个任务运行实例。

```python
from typing import Literal


RunStatus = Literal[
    "created",
    "running",
    "waiting_for_tool",
    "waiting_for_approval",
    "paused",
    "completed",
    "failed",
    "cancelled",
]


class Run(BaseModel):
    id: str
    agent_id: str
    task_type: str
    input: dict[str, Any]
    status: RunStatus
    step_count: int = 0
    context_summary: str | None = None
    current_state: dict[str, Any] = Field(default_factory=dict)
```

### ToolSpec

```python
class ToolSpec(BaseModel):
    name: str
    description: str
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    safety_mode: str = "read_only"
    approval_required: bool = False
```

### SkillSpec

```python
class SkillSpec(BaseModel):
    id: str
    name: str
    version: str
    description: str
    task_types: list[str]
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    recommended_tools: list[str] = Field(default_factory=list)
```

### Event

```python
class RunEvent(BaseModel):
    run_id: str
    type: str
    payload: dict[str, Any]
    ts: float
```

### Artifact

```python
class Artifact(BaseModel):
    id: str
    run_id: str
    kind: str
    name: str
    content: dict[str, Any] | str
    metadata: dict[str, Any] = Field(default_factory=dict)
```

## 10.3 推荐目录结构

```text
app/
  api/
  core/
    models.py
    policies.py
    prompts.py
  runtime/
    runner.py
    planner.py
    tool_dispatcher.py
    memory.py
    events.py
    approvals.py
  skills/
    registry.py
    builtin/
  tools/
    registry.py
    builtin/
  stores/
    runs.py
    artifacts.py
    events.py
    skills.py
    tools.py
  evals/
  apps/
    novel_agent/
tests/
```

## 10.4 一个最小 run loop 应该怎么写

成熟框架做的最核心事情，其实就是 run loop。

原生开发时，最小逻辑可以写成这样：

```python
class AgentRunner:
    def __init__(self, model_client, tool_registry, skill_registry, stores):
        self.model_client = model_client
        self.tool_registry = tool_registry
        self.skill_registry = skill_registry
        self.stores = stores

    async def run(self, run: Run, agent: AgentSpec) -> Run:
        self._emit(run.id, "run_started", {"agent_id": agent.id})
        run.status = "running"
        self.stores.runs.save(run)

        while run.step_count < agent.max_steps:
            run.step_count += 1

            state = self._build_runtime_state(run, agent)
            model_output = await self.model_client.respond(state)

            if model_output.type == "final":
                artifact = Artifact(
                    id=self._id(),
                    run_id=run.id,
                    kind="final_answer",
                    name="final_answer",
                    content=model_output.content,
                )
                self.stores.artifacts.save(artifact)
                run.status = "completed"
                self._emit(run.id, "run_completed", {"artifact_id": artifact.id})
                self.stores.runs.save(run)
                return run

            if model_output.type == "tool_call":
                tool = self.tool_registry.get(model_output.tool_name)
                self._check_policy(run, agent, tool)
                result = await self._execute_tool(tool, model_output.arguments)
                self._update_state_from_tool(run, tool.name, result)
                continue

            if model_output.type == "state_update":
                run.current_state.update(model_output.delta)
                self._emit(run.id, "state_updated", {"delta": model_output.delta})
                self.stores.runs.save(run)
                continue

        run.status = "failed"
        self._emit(run.id, "run_failed", {"reason": "max_steps_exceeded"})
        self.stores.runs.save(run)
        return run
```

这段代码看起来简单，但已经包含了成熟框架最核心的能力雏形：

- 任务循环
- 事件记录
- tool dispatch
- 状态更新
- 最终产物存储
- 失败退出

## 10.5 model client 不要写死

建议做一个统一接口。

```python
class ModelClient:
    async def respond(self, runtime_state: dict[str, Any]) -> Any:
        raise NotImplementedError
```

然后做具体实现：

- `OpenAIModelClient`
- `AnthropicModelClient`
- `MockModelClient`

这样：

- 测试容易做
- 可切 provider
- 可做 fallback

## 10.6 自己实现 tool registry

很多框架在这一层做了很多封装，但本质很简单。

```python
class Tool:
    spec: ToolSpec

    async def execute(self, args: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.spec.name] = tool

    def get(self, name: str) -> Tool:
        return self._tools[name]
```

### 小说分析中的例子

```python
class SearchPassagesTool(Tool):
    spec = ToolSpec(
        name="search_passages",
        description="Search relevant passages by query and optional filters.",
        input_schema={
            "type": "object",
            "properties": {
                "book_id": {"type": "string"},
                "query": {"type": "string"},
                "top_k": {"type": "integer"},
            },
            "required": ["book_id", "query"],
        },
        output_schema={
            "type": "object",
            "properties": {
                "hits": {"type": "array"},
            },
            "required": ["hits"],
        },
    )

    async def execute(self, args: dict[str, Any]) -> dict[str, Any]:
        return {"hits": []}
```

## 10.7 skill runtime 怎么自己写

如果不借助框架，skill 最好不要只是一段 prompt 文本。

建议 skill 运行时做两层：

### 静态部分

- skill 元数据
- skill prompt 模板
- 输入输出 schema

### 动态部分

- skill 执行器
- skill 路由器
- skill 结果校验器

例如：

```python
class SkillExecutor:
    def __init__(self, model_client):
        self.model_client = model_client

    async def run(self, skill: SkillSpec, payload: dict[str, Any]) -> dict[str, Any]:
        prompt = self._render_prompt(skill, payload)
        result = await self.model_client.respond(
            {"messages": [{"role": "system", "content": prompt}]}
        )
        return self._validate_output(skill, result.content)
```

### 为什么要单独做 skill executor

因为后面你可以加入：

- tool-enabled skill
- skill eval
- skill version compare
- skill-specific retry

## 10.8 Memory 不要只做聊天记录

原生开发时，建议至少分 4 种。

### 1. Conversation Memory

短期消息上下文。

### 2. Task State Memory

当前 run 的阶段、已完成步骤、未完成任务。

### 3. Artifact Memory

所有中间结果。

### 4. Knowledge Memory

外部知识库，例如小说的人物、事件、章节索引。

### 一个很重要的原则

真正应该被恢复的是：

- `task state`
- `artifacts`
- `knowledge pointers`

不是原始消息历史全文。

## 10.9 原生实现 approval

不要只在前端弹框，要把审批做成运行时状态。

```python
class ApprovalDecision(BaseModel):
    run_id: str
    action: str
    approved: bool
    approver: str
    reason: str | None = None
```

当某 tool 需要审批时：

- run 状态改为 `waiting_for_approval`
- 写 event
- 等审批结果
- 再 resume

## 10.10 原生实现 resume

resume 不应该是“把全部历史重新发给模型”。

更合理的做法：

1. 从数据库取 run
2. 从 artifact store 取关键中间产物
3. 从 task state 知道当前阶段
4. 构建精简上下文摘要
5. 从对应节点继续

## 10.11 建议的 API

### Run API

```text
POST /runs
GET /runs/{run_id}
POST /runs/{run_id}/resume
POST /runs/{run_id}/cancel
GET /runs/{run_id}/events
GET /runs/{run_id}/artifacts
```

### Skill API

```text
POST /skills/register
GET /skills
GET /skills/{skill_id}
POST /skills/{skill_id}/test
```

### Tool API

```text
GET /tools
GET /tools/{tool_name}
POST /tools/{tool_name}/dry-run
```

### Eval API

```text
POST /evals
GET /evals/{eval_id}
GET /evals/{eval_id}/report
```

## 10.12 你们真正要自己写的部分

如果你们坚持原生开发，最值得自己掌控的是：

- agent spec
- run state machine
- tool registry
- skill registry
- event / trace model
- artifact store
- eval runner
- policy engine

这些部分决定你们产品未来能否扩展，不应该完全外包给框架。

## 10.13 本章结论

原生 Python 开发 agent runtime 的关键不是“代码量有多大”，而是抽象是否稳定。

你们只要把下面这几件事写对：

- `spec`
- `run loop`
- `tool dispatch`
- `state`
- `artifact`
- `trace`
- `policy`
- `eval`

就已经抓住了成熟框架 80% 的核心价值。
