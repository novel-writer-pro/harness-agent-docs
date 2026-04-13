# 16. Native Python Code Walkthrough

这一章把前面的设计继续往下推，变成“按文件和模块来理解，应该怎么开始写代码”。

目标：

- 不是给你一份超长成品代码
- 而是给你一套逐文件实现顺序
- 让你们团队能从空仓库开始，按正确方式把原生 Python harness agent 搭起来

## 16.1 推荐的最小起点

建议先做一个最小系统，只包含：

- 一个 `FastAPI` 服务
- 一个 `Run API`
- 一个 `Tool Registry`
- 一个 `Model Client`
- 一个 `Runner`
- 一个 SQLite 持久化层
- 一个小说章节摘要的最小场景

不要一上来做：

- 多 provider 高可用
- 分布式执行
- 通用图编排器
- 可视化控制台

## 16.2 第一个文件：`app/core/config.py`

这个文件只做一件事：统一配置。

建议放：

- 模型 provider 配置
- 数据库配置
- 默认超时
- 日志级别
- feature flags

示意：

```python
from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "native-harness-agent"
    database_url: str = "sqlite:///./app.db"
    default_model: str = "gpt-4.1"
    max_steps_default: int = 20
    request_timeout_seconds: int = 60
```

### 为什么重要

很多项目后面很乱，就是因为配置散落在：

- API 里
- runtime 里
- tool 里
- prompt 里

## 16.3 第二个文件：`app/models/*.py`

这一层是所有系统对象的边界。

建议最先写：

- `agent.py`
- `run.py`
- `event.py`
- `artifact.py`
- `tool.py`
- `skill.py`
- `error.py`

### 原则

- 关键对象一开始就用 Pydantic 定死
- 先把 schema 写清楚，再写执行逻辑

### 一个好习惯

每写一个模型，就写 2 到 3 个最小单测：

- 正常 case
- 缺字段 case
- 类型错误 case

## 16.4 第三个文件：`app/stores/db.py`

先建立数据库连接与 session 管理。

无论你用：

- SQLAlchemy ORM
- SQLAlchemy Core
- 甚至直接 sqlite3

目标都一样：

- `runs/events/artifacts` 可靠落盘

### 推荐策略

第一版可以很朴素：

- SQLite
- 同步写入
- 简单 repository 封装

### 不要过早复杂化

先不要引入：

- 分库分表
- CQRS
- 事件总线

## 16.5 第四个文件：`app/stores/runs.py`

这一层建议做 repository，而不是到处直接写 SQL。

推荐方法：

- `create_run`
- `get_run`
- `update_run`
- `list_runs`
- `save_state`

### 为什么值得单独做

因为后面你会经常变：

- status
- step_count
- current_node
- current_state
- context_summary

如果没有 repository，运行时逻辑会和数据库细节耦死。

## 16.6 第五个文件：`app/runtime/event_emitter.py`

这层很容易被忽略，但建议尽早写。

目标：

- 所有关键动作统一写 event

推荐接口：

```python
class EventEmitter:
    def emit(self, run_id: str, type: str, payload: dict, node: str | None = None):
        ...
```

### 为什么要先写

因为后面：

- 调试靠它
- replay 靠它
- eval 过程分析靠它

## 16.7 第六个文件：`app/tools/base.py`

所有工具都继承统一抽象。

```python
class BaseTool:
    spec: ToolSpec

    async def execute(self, args: dict) -> dict:
        raise NotImplementedError
```

### 关键原则

- tool 是动作单元
- tool 不是 agent
- tool 不应决定 workflow

## 16.8 第七个文件：`app/tools/registry.py`

建议做一个简单注册器。

```python
class ToolRegistry:
    def __init__(self):
        self._items = {}

    def register(self, tool: BaseTool):
        self._items[tool.spec.name] = tool

    def get(self, name: str) -> BaseTool:
        return self._items[name]
```

### 第一版为什么不用自动发现

因为显式注册更容易理解，也更容易 debug。

## 16.9 第八个文件：`app/providers/base.py`

定义统一模型客户端协议。

```python
class BaseModelClient:
    async def respond(self, state: dict) -> "ModelAction":
        raise NotImplementedError
```

### 关键设计

无论底层是 OpenAI 还是 Anthropic，尽量统一输出成：

- `final`
- `tool_call`
- `state_update`
- `select_skill`

这会极大简化 runtime。

## 16.10 第九个文件：`app/runtime/state_builder.py`

这层负责构建传给模型的运行时上下文。

建议输入：

- run
- agent
- recent events
- relevant artifacts
- allowed tools

建议输出：

- system instructions
- task input
- current state summary
- available tools schema
- relevant evidence snippets

### 一个重要边界

state builder 负责“构造上下文”，不负责“决定业务逻辑”。

## 16.11 第十个文件：`app/runtime/tool_dispatcher.py`

负责：

- tool 查找
- 参数校验
- policy 检查
- 执行
- 结果包装

建议统一返回 `ToolResult`。

### 为什么不要在 runner 里直接执行 tool

因为后面你会加入：

- retry
- timeout
- approval
- metrics

## 16.12 第十一个文件：`app/runtime/policy_engine.py`

推荐最少做这些检查：

- tool 是否允许
- 是否超预算
- 是否超步数
- 是否需要审批

示意：

```python
class PolicyEngine:
    def check_tool(self, run, agent, tool_spec):
        ...

    def check_step_limit(self, run, agent):
        ...
```

### 为什么要独立

因为 policy 是系统规则，不应该埋在 prompt 或 tool 逻辑里。

## 16.13 第十二个文件：`app/runtime/runner.py`

这是整个系统核心。

最小职责：

- 读取 run 和 agent
- 构建 state
- 调模型
- 处理 action
- 更新 run
- 发事件

### 推荐拆法

不要把所有逻辑写在一个 500 行的 `run()` 函数里。

拆成：

- `_build_state`
- `_call_model`
- `_handle_action`
- `_handle_tool_call`
- `_handle_final`
- `_fail_run`

## 16.14 第十三个文件：`app/api/runs.py`

最先只做 4 个接口就够：

- `POST /runs`
- `GET /runs/{id}`
- `GET /runs/{id}/events`
- `POST /runs/{id}/resume`

### 为什么先做这 4 个

因为它们已经足够支撑：

- 创建任务
- 跑任务
- 看轨迹
- 中断恢复

## 16.15 第十四个文件：`app/apps/novel_agent/spec.py`

这里不要写运行时逻辑，只定义：

- 用什么模型
- 允许哪些 tool
- 允许哪些 skill
- 默认 policy

例如：

```python
NOVEL_AGENT = AgentSpec(
    id="novel-agent-v1",
    name="Novel Agent",
    version="0.1.0",
    model="gpt-4.1",
    system_prompt="You are a grounded literary analysis agent...",
    tool_names=["get_chapter", "search_passages", "write_report_section"],
    skill_ids=["chapter_summary", "character_arc"],
)
```

## 16.16 第十五个文件：`app/apps/novel_agent/workflow.py`

第一版直接用代码表达 workflow。

```python
WORKFLOW = {
    "START": "LOAD_CONTEXT",
    "LOAD_CONTEXT": "RETRIEVE_PASSAGES",
    "RETRIEVE_PASSAGES": "ANALYZE",
    "ANALYZE": "WRITE_REPORT",
    "WRITE_REPORT": "END",
}
```

### 一开始为什么不做图引擎

因为你们当前目标是理解核心原理，不是做可视化编排器。

## 16.17 第十六个文件：`app/evals/runner.py`

尽早写一个最小 eval runner。

支持：

- 读取一个 dataset
- 循环调用 run
- 收集 artifact
- 计算几个基础指标

### 第一版只做离线 eval

足够了。

## 16.18 一个建议的开发顺序

### 里程碑 1：最小 API + schema

完成标志：

- 能创建 run
- 能存数据库

### 里程碑 2：最小 run loop

完成标志：

- 模型能返回 final answer

### 里程碑 3：tool loop

完成标志：

- 模型能发起 tool 调用
- tool 结果能回注状态

### 里程碑 4：trace + artifacts

完成标志：

- 能看清运行过程

### 里程碑 5：resume + eval

完成标志：

- 出错后可恢复
- 新版本可回归

## 16.19 最容易出问题的地方

### 问题 1：状态对象无限膨胀

解决：

- 区分 state 和 artifacts

### 问题 2：tool 返回过于自由

解决：

- 必须 schema 化

### 问题 3：prompt 承担太多逻辑

解决：

- 逻辑迁回 runtime / policy / workflow

### 问题 4：没有 trace

解决：

- 所有关键动作都 emit event

## 16.20 本章结论

原生 Python 开发时，最好的推进方式不是“先搭一个大框架”，而是：

1. 先把对象模型写清楚
2. 再把 run loop 跑通
3. 再把 tool loop 跑通
4. 再加 trace / artifacts / resume / eval

这条路线最稳，也最容易真正理解 harness agent 的内核。
