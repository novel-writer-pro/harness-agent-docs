# 13. Native Python Reference Implementation

这一章给你一份“最小但正确”的原生 Python harness agent 参考实现教程。

目标不是一次做成通用平台，而是先做出一个具备下面能力的最小系统：

- 能注册 agent
- 能注册 tools
- 能运行一个多步任务
- 能保存 run 状态
- 能记录事件
- 能保存 artifacts
- 能支持 resume
- 能接小说分析场景

## 13.1 先定义实现目标

建议把第一版目标控制在：

- 单 agent
- 单 worker
- 同步或轻量异步执行
- SQLite 或 PostgreSQL
- 本地 tool registry
- 基础 trace
- 基础 eval

不要第一版就做：

- 多 agent
- 分布式调度
- 可视化编排器
- 通用插件市场

## 13.2 推荐项目结构

```text
app/
  main.py
  api/
    runs.py
    agents.py
    tools.py
    skills.py
    evals.py
  core/
    config.py
    logging.py
    ids.py
    errors.py
    types.py
  models/
    agent.py
    run.py
    event.py
    artifact.py
    tool.py
    skill.py
    approval.py
  runtime/
    runner.py
    loop.py
    planner.py
    state_builder.py
    tool_dispatcher.py
    artifact_manager.py
    event_emitter.py
    approval_manager.py
    resume.py
    policy_engine.py
  providers/
    base.py
    openai_client.py
    anthropic_client.py
    mock_client.py
  skills/
    registry.py
    executor.py
    builtin/
      chapter_summary.py
      character_extraction.py
      character_arc.py
  tools/
    registry.py
    base.py
    builtin/
      get_chapter.py
      search_passages.py
      query_character_graph.py
      write_report_section.py
  stores/
    db.py
    agents.py
    runs.py
    events.py
    artifacts.py
    tools.py
    skills.py
  evals/
    runner.py
    metrics.py
    datasets/
  apps/
    novel_agent/
      spec.py
      workflow.py
      prompts.py
      policies.py
tests/
docs/
```

## 13.3 系统分层

### API 层

对外暴露：

- 创建 run
- 查询 run
- resume
- 列出 events
- 列出 artifacts

### Runtime 层

核心执行引擎，负责：

- 构建上下文
- 调模型
- 分发 tool
- 更新状态
- 写 event
- 写 artifact

### Provider 层

统一不同模型供应商的调用接口。

### Tool 层

封装所有外部动作。

### Skill 层

封装任务方法论。

### Store 层

负责持久化。

### App 层

放具体产品逻辑，例如小说分析 agent。

## 13.4 核心数据模型

### Agent

```python
from pydantic import BaseModel, Field
from typing import Any


class AgentModel(BaseModel):
    id: str
    name: str
    model: str
    system_prompt: str
    skill_ids: list[str] = Field(default_factory=list)
    tool_names: list[str] = Field(default_factory=list)
    workflow_id: str | None = None
    policies: dict[str, Any] = Field(default_factory=dict)
```

### Run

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


class RunModel(BaseModel):
    id: str
    agent_id: str
    task_type: str
    status: RunStatus
    step_count: int = 0
    input: dict[str, Any]
    current_node: str | None = None
    current_state: dict[str, Any] = Field(default_factory=dict)
    context_summary: str | None = None
    error: dict[str, Any] | None = None
```

### Event

```python
class EventModel(BaseModel):
    id: str
    run_id: str
    type: str
    payload: dict[str, Any]
    created_at: str
```

### Artifact

```python
class ArtifactModel(BaseModel):
    id: str
    run_id: str
    kind: str
    name: str
    content: dict[str, Any] | str
    metadata: dict[str, Any] = Field(default_factory=dict)
```

### Tool

```python
class ToolSpec(BaseModel):
    name: str
    description: str
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    safety_mode: str
    approval_required: bool = False
```

## 13.5 最小数据库表设计

如果先用 SQLite / PostgreSQL，建议至少有这些表。

### agents

- `id`
- `name`
- `model`
- `system_prompt`
- `config_json`
- `created_at`

### runs

- `id`
- `agent_id`
- `task_type`
- `status`
- `step_count`
- `input_json`
- `current_node`
- `current_state_json`
- `context_summary`
- `error_json`
- `created_at`
- `updated_at`

### events

- `id`
- `run_id`
- `type`
- `payload_json`
- `created_at`

### artifacts

- `id`
- `run_id`
- `kind`
- `name`
- `content_json`
- `metadata_json`
- `created_at`

### tools

- `name`
- `spec_json`
- `created_at`

### skills

- `id`
- `version`
- `spec_json`
- `created_at`

### approvals

- `id`
- `run_id`
- `action`
- `status`
- `decision_json`
- `created_at`

## 13.6 运行时最小主循环

### Step 1：创建 run

用户发起请求：

```json
{
  "agent_id": "novel-agent-v1",
  "task_type": "character_arc_analysis",
  "input": {
    "book_id": "book_001",
    "character_name": "林澈"
  }
}
```

系统做：

- 创建 run 记录
- 写 `run_created` event
- 初始化 `current_node`

### Step 2：构建 runtime state

把下面内容组合起来：

- agent spec
- run input
- current state
- relevant artifacts
- selected skills
- allowed tools
- context summary

不要直接把数据库里所有信息都塞进模型。

### Step 3：调用模型

你需要统一 provider 输出格式。

建议规范成：

```python
class ModelAction(BaseModel):
    type: str
    content: dict | str | None = None
    tool_name: str | None = None
    arguments: dict | None = None
```

模型侧最终统一成几类动作：

- `final`
- `tool_call`
- `state_update`
- `request_approval`
- `select_skill`

### Step 4：分发动作

#### final

- 写 final artifact
- 更新 run 状态为 `completed`

#### tool_call

- 查 tool registry
- 走 policy engine
- 需要审批则挂起
- 否则执行
- 保存 tool 结果 artifact
- 写 event
- 更新 current state

#### state_update

- 合并状态
- 写 event

#### request_approval

- 状态切到 `waiting_for_approval`
- 写 approval 记录

### Step 5：继续循环或退出

直到：

- 成功完成
- 失败
- 超步数
- 被取消

## 13.7 一个推荐的 Runner 结构

```python
class AgentRunner:
    def __init__(
        self,
        providers,
        run_store,
        event_store,
        artifact_store,
        tool_registry,
        skill_registry,
        policy_engine,
    ):
        self.providers = providers
        self.run_store = run_store
        self.event_store = event_store
        self.artifact_store = artifact_store
        self.tool_registry = tool_registry
        self.skill_registry = skill_registry
        self.policy_engine = policy_engine

    async def run(self, run_id: str) -> None:
        run = self.run_store.get(run_id)
        agent = self._load_agent(run.agent_id)
        provider = self.providers.for_model(agent.model)

        self._emit(run.id, "run_started", {"agent_id": agent.id})
        run.status = "running"
        self.run_store.save(run)

        while True:
            state = self._build_state(run, agent)
            action = await provider.respond(state)
            should_stop = await self._handle_action(run, agent, action)
            if should_stop:
                break
```

### 为什么这样拆

这样你后面可以逐步替换：

- provider
- policy
- workflow
- memory builder
- skill router

## 13.8 小说分析 app 如何接进来

建议不要把小说产品逻辑写进通用 runtime。

而是在 `apps/novel_agent/` 中定义：

- `spec.py`
- `workflow.py`
- `prompts.py`
- `policies.py`

### spec.py

定义这个 agent 用哪些 skill 和 tool。

### workflow.py

定义节点：

- `LOAD_BOOK_CONTEXT`
- `RETRIEVE_RELEVANT_PASSAGES`
- `EXTRACT_ARC_EVENTS`
- `SYNTHESIZE_ARC`
- `WRITE_REPORT`

### prompts.py

放场景相关提示模板。

### policies.py

定义：

- 最大步骤数
- 最大 token / cost
- 可调用哪些 tool

## 13.9 如何实现最小 workflow

第一版建议不要做通用 DAG 编辑器，先做代码声明式 workflow。

```python
WORKFLOW = {
    "START": "LOAD_BOOK_CONTEXT",
    "LOAD_BOOK_CONTEXT": "RETRIEVE_RELEVANT_PASSAGES",
    "RETRIEVE_RELEVANT_PASSAGES": "EXTRACT_ARC_EVENTS",
    "EXTRACT_ARC_EVENTS": "SYNTHESIZE_ARC",
    "SYNTHESIZE_ARC": "WRITE_REPORT",
    "WRITE_REPORT": "END",
}
```

如果某一步失败，可以：

- 重试当前节点
- 回到上一个节点
- 终止并保存失败状态

## 13.10 你们要怎样做 trace 才够用

最少记录这些信息：

### 每次模型调用

- 使用哪个 provider / model
- 输入摘要
- 输出类型
- latency
- token 用量

### 每次 tool 调用

- tool 名
- 参数
- 成功或失败
- 返回摘要

### 每次状态变更

- 哪些字段变了
- 当前节点是什么

### 每次 artifact 写入

- 写了什么
- 属于哪个阶段

## 13.11 最小 resume 机制

### 恢复时做什么

1. 读取 run
2. 读取 current_node
3. 读取 current_state
4. 读取当前节点之前的重要 artifacts
5. 构建 resume prompt 或 resume state
6. 从当前节点继续

### 不该做什么

- 不要把所有历史消息全文重新发送
- 不要丢失中间 artifacts
- 不要让模型自己猜现在做到哪了

## 13.12 最小 eval 实现

### 先做离线 eval

表结构可以很简单：

- `eval_runs`
- `eval_cases`
- `eval_results`

### 小说场景的 case 示例

```json
{
  "task_type": "character_arc_analysis",
  "input": {
    "book_id": "book_001",
    "character_name": "林澈"
  },
  "expected": {
    "must_include_events": ["离家", "拜师", "决裂", "和解"],
    "must_have_citations": true
  }
}
```

### 最小指标

- schema_valid
- citation_present
- coverage_score
- consistency_score

## 13.13 最小 API 设计

### 创建 run

`POST /runs`

请求：

```json
{
  "agent_id": "novel-agent-v1",
  "task_type": "chapter_summary",
  "input": {
    "book_id": "book_001",
    "chapter_id": 12
  }
}
```

### 查询 run

`GET /runs/{run_id}`

### 查看事件

`GET /runs/{run_id}/events`

### 查看产物

`GET /runs/{run_id}/artifacts`

### resume

`POST /runs/{run_id}/resume`

### 提交审批

`POST /runs/{run_id}/approvals`

## 13.14 开发顺序建议

### 第 1 步

先写：

- `models/`
- `stores/`
- `tools/registry.py`
- `providers/base.py`

### 第 2 步

再写：

- `runtime/runner.py`
- `runtime/tool_dispatcher.py`
- `runtime/event_emitter.py`

### 第 3 步

接入一个最简单的小说场景：

- `get_chapter`
- `chapter_summary`

### 第 4 步

加：

- `artifact_store`
- `resume`
- `eval`

### 第 5 步

最后才考虑：

- skill router
- 多 workflow
- 多 agent

## 13.15 你们什么时候算是“做对了”

出现下面这些信号，说明参考实现走在正确方向上：

- 一个 run 中断后可以继续
- 一个 tool 改 schema 后能快速定位影响
- 一个 skill 改版后能做回归比较
- 事件日志足够解释大多数失败
- 新增一个小说分析任务类型不需要改动 runtime 核心

## 13.16 本章结论

原生 Python 参考实现最重要的，不是“功能很多”，而是：

- 抽象清楚
- 数据模型清楚
- 运行循环清楚
- 可恢复
- 可观测
- 能承接具体产品

只要这 6 点成立，你们就已经有了自己的 harness agent 内核。
