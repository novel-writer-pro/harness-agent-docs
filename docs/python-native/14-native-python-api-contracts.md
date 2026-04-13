# 14. Native Python API Contracts

这一章把前面提到的原生 Python harness agent 进一步细化到“接口契约”层面。

目标是让你们在正式写代码前，先把这些东西定义稳定：

- 请求和响应 schema
- event schema
- artifact schema
- tool 协议
- skill 协议
- error code
- run 生命周期

如果这一层不稳定，后面的 runtime、前端、eval、trace 都会很痛苦。

## 14.1 总体设计原则

### 原则 1：所有核心对象都是显式 schema

不要依赖隐式约定。

### 原则 2：请求和响应尽量稳定、可版本化

不要让每个接口都随着内部实现变化而变。

### 原则 3：错误必须结构化

不能只返回：

- `"something went wrong"`

### 原则 4：event 和 artifact 是一等公民

它们不是调试信息，而是系统核心数据。

### 原则 5：tool 和 skill 要做成协议，而不是散装函数

这样以后才能复用、测试、热插拔。

## 14.2 推荐的基础类型

建议统一放在 `app/core/types.py` 或 `app/contracts/` 目录。

### ResourceId

```python
from pydantic import BaseModel, Field
from typing import Any, Literal


class ResourceId(BaseModel):
    value: str = Field(min_length=1)
```

### Timestamp

建议服务端统一输出 ISO 8601 UTC 字符串。

例如：

- `2026-04-12T14:35:02Z`

### Money / Usage

```python
class UsageInfo(BaseModel):
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0
    estimated_cost_usd: float = 0.0
```

## 14.3 AgentSpec 合同

### 目标

AgentSpec 描述一个 agent 的静态定义。

### 推荐字段

```python
class AgentSpec(BaseModel):
    id: str
    name: str
    version: str
    description: str
    model: str
    system_prompt: str
    skill_ids: list[str] = []
    tool_names: list[str] = []
    workflow_id: str | None = None
    max_steps: int = 20
    max_cost_usd: float = 5.0
    policies: dict[str, Any] = {}
    metadata: dict[str, Any] = {}
```

### 设计建议

- `id` 和 `version` 分开
- `policies` 不要塞进 prompt
- `metadata` 留给后续扩展

## 14.4 Run 合同

### RunStatus

```python
RunStatus = Literal[
    "created",
    "running",
    "waiting_for_tool",
    "waiting_for_approval",
    "paused",
    "resuming",
    "completed",
    "failed",
    "cancelled",
]
```

### RunRequest

```python
class RunRequest(BaseModel):
    agent_id: str
    task_type: str
    input: dict[str, Any]
    user_id: str | None = None
    session_id: str | None = None
    idempotency_key: str | None = None
    options: dict[str, Any] = {}
```

### RunResponse

```python
class RunResponse(BaseModel):
    id: str
    agent_id: str
    task_type: str
    status: str
    current_node: str | None = None
    step_count: int = 0
    created_at: str
```

### RunDetail

```python
class RunDetail(BaseModel):
    id: str
    agent_id: str
    task_type: str
    status: str
    step_count: int
    current_node: str | None = None
    current_state: dict[str, Any]
    context_summary: str | None = None
    input: dict[str, Any]
    error: dict[str, Any] | None = None
    usage: UsageInfo | None = None
    created_at: str
    updated_at: str
```

### 为什么要 `RunResponse` 和 `RunDetail` 分开

因为列表页和详情页需求不同。

列表不应返回过多大对象。

## 14.5 Event 合同

Event 是整个系统的骨架。

### EventType 推荐集合

- `run_created`
- `run_started`
- `node_entered`
- `node_exited`
- `skill_selected`
- `tool_call_requested`
- `tool_call_started`
- `tool_call_succeeded`
- `tool_call_failed`
- `approval_requested`
- `approval_submitted`
- `approval_granted`
- `approval_rejected`
- `state_updated`
- `artifact_created`
- `summary_updated`
- `run_paused`
- `run_resumed`
- `run_completed`
- `run_failed`
- `run_cancelled`

### Event 模型

```python
class RunEvent(BaseModel):
    id: str
    run_id: str
    type: str
    node: str | None = None
    payload: dict[str, Any]
    usage: UsageInfo | None = None
    created_at: str
```

### payload 设计建议

payload 里只放与该事件强相关的信息。

不要把所有上下文都重复塞进去。

### 示例

```json
{
  "id": "evt_001",
  "run_id": "run_001",
  "type": "tool_call_succeeded",
  "node": "RETRIEVE_RELEVANT_PASSAGES",
  "payload": {
    "tool_name": "search_passages",
    "arguments": {
      "book_id": "book_001",
      "query": "林澈 决裂 和解",
      "top_k": 5
    },
    "result_summary": {
      "hit_count": 5
    }
  },
  "created_at": "2026-04-12T14:35:02Z"
}
```

## 14.6 Artifact 合同

Artifact 是任务产出的中间结果或最终结果。

### 推荐种类

- `plan`
- `retrieval_result`
- `chapter_summary`
- `entity_table`
- `timeline`
- `graph_snapshot`
- `analysis_result`
- `final_answer`
- `report_section`

### 模型

```python
class Artifact(BaseModel):
    id: str
    run_id: str
    kind: str
    name: str
    node: str | None = None
    content: dict[str, Any] | str
    metadata: dict[str, Any] = {}
    created_at: str
```

### metadata 推荐字段

- `source`
- `chapter_id`
- `scene_id`
- `version`
- `tool_name`
- `skill_id`

## 14.7 Tool 协议

tool 不要只定义执行函数，建议定义完整协议。

### ToolSpec

```python
class ToolSpec(BaseModel):
    name: str
    description: str
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    safety_mode: Literal[
        "read_only",
        "internal_write",
        "external_side_effect",
    ] = "read_only"
    approval_required: bool = False
    timeout_seconds: int = 30
    retryable: bool = True
    tags: list[str] = []
```

### ToolResult

```python
class ToolResult(BaseModel):
    ok: bool
    data: dict[str, Any] | None = None
    error: dict[str, Any] | None = None
    summary: dict[str, Any] = {}
```

### Tool 协议建议

每个 tool 实现：

- `spec`
- `execute`
- `dry_run` 可选
- `validate_args` 可选

### 重要设计原则

- 不要让 tool 返回非结构化长文本作为唯一结果
- 不要让 tool 输入参数含糊不清
- 不要让一个 tool 同时干 10 件事

## 14.8 Skill 协议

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
    recommended_tools: list[str] = []
    tags: list[str] = []
```

### SkillExecutionRequest

```python
class SkillExecutionRequest(BaseModel):
    skill_id: str
    input: dict[str, Any]
    run_id: str | None = None
    node: str | None = None
```

### SkillExecutionResult

```python
class SkillExecutionResult(BaseModel):
    ok: bool
    output: dict[str, Any] | None = None
    error: dict[str, Any] | None = None
    citations: list[dict[str, Any]] = []
```

### 技术建议

skill 不应偷偷做外部副作用。

如果 skill 需要用 tool，应该通过 runtime 或 skill executor 显式调度。

## 14.9 Approval 合同

### ApprovalRequest

```python
class ApprovalRequest(BaseModel):
    run_id: str
    action: str
    tool_name: str | None = None
    reason: str
    payload: dict[str, Any]
```

### ApprovalDecision

```python
class ApprovalDecision(BaseModel):
    run_id: str
    action: str
    approved: bool
    approver: str
    note: str | None = None
```

### 为什么 approval 也要合同化

因为它本身也是可追踪的业务对象，不只是一个 UI 按钮。

## 14.10 Error 合同

强烈建议定义统一错误模型。

### ErrorResponse

```python
class ErrorResponse(BaseModel):
    code: str
    message: str
    retryable: bool = False
    details: dict[str, Any] = {}
    request_id: str | None = None
```

### 推荐错误码

- `invalid_request`
- `agent_not_found`
- `run_not_found`
- `tool_not_found`
- `skill_not_found`
- `policy_denied`
- `approval_required`
- `validation_failed`
- `provider_error`
- `tool_execution_failed`
- `run_conflict`
- `run_terminal_state`
- `internal_error`

### 一个原则

前端和上层系统应尽量依赖 `code`，而不是解析 message 文本。

## 14.11 Run API 契约

### POST /runs

请求：

```json
{
  "agent_id": "novel-agent-v1",
  "task_type": "chapter_summary",
  "input": {
    "book_id": "book_001",
    "chapter_id": 12
  },
  "idempotency_key": "summary-book001-ch12"
}
```

响应：

```json
{
  "id": "run_001",
  "agent_id": "novel-agent-v1",
  "task_type": "chapter_summary",
  "status": "created",
  "current_node": "START",
  "step_count": 0,
  "created_at": "2026-04-12T14:35:02Z"
}
```

### GET /runs/{run_id}

返回 `RunDetail`。

### POST /runs/{run_id}/resume

请求：

```json
{
  "reason": "manual_resume"
}
```

### POST /runs/{run_id}/cancel

请求：

```json
{
  "reason": "user_cancelled"
}
```

### GET /runs/{run_id}/events

返回：

```json
{
  "items": []
}
```

### GET /runs/{run_id}/artifacts

支持过滤：

- `kind`
- `node`
- `limit`

## 14.12 Tool Registry API 契约

### GET /tools

返回 tool spec 列表。

### GET /tools/{name}

返回单个 `ToolSpec`。

### POST /tools/{name}/dry-run

用来验证参数和权限，不真正执行副作用。

## 14.13 Skill Registry API 契约

### GET /skills

### GET /skills/{skill_id}

### POST /skills/{skill_id}/test

请求：

```json
{
  "input": {
    "book_id": "book_001",
    "character_name": "林澈"
  }
}
```

## 14.14 Eval API 契约

### POST /evals

```json
{
  "target_type": "agent",
  "target_id": "novel-agent-v1",
  "dataset_id": "character-arc-devset-v1"
}
```

### GET /evals/{eval_id}

### GET /evals/{eval_id}/report

### EvalReport 推荐字段

- `pass_rate`
- `schema_valid_rate`
- `citation_rate`
- `consistency_score`
- `latency_p50`
- `latency_p95`
- `cost_avg`

## 14.15 Provider 统一输出契约

不同模型厂商返回格式不同，你们自己的 runtime 应统一抽象。

### ModelAction

```python
class ModelAction(BaseModel):
    type: Literal[
        "final",
        "tool_call",
        "state_update",
        "select_skill",
        "request_approval",
    ]
    content: dict[str, Any] | str | None = None
    tool_name: str | None = None
    arguments: dict[str, Any] | None = None
    skill_id: str | None = None
    state_delta: dict[str, Any] | None = None
```

### 为什么要统一

因为：

- 方便切换 provider
- 方便测试
- 方便 mock
- 方便 eval

## 14.16 状态契约

建议 `current_state` 不做完全自由 dict，至少定义关键字段。

### Novel 场景示例

```python
class NovelRunState(BaseModel):
    book_id: str
    target_character: str | None = None
    retrieved_passage_ids: list[str] = []
    extracted_event_ids: list[str] = []
    report_section_ids: list[str] = []
    confidence: float | None = None
```

### 原则

关键状态字段越明确，resume 和 debug 越容易。

## 14.17 接口版本化建议

### URL 版本化

- `/v1/runs`

### Spec 版本化

- `agent.version`
- `skill.version`
- `tool schema version`

### Event 兼容性

尽量新增字段，不要轻易删除字段。

## 14.18 本章结论

接口契约层是你们自己平台最值钱的资产之一。

它的作用不是“看起来规范”，而是确保：

- runtime 能稳定演进
- 前后端能协作
- 多 provider 能切换
- eval 能复用
- trace 能分析

如果这一层一开始就混乱，后面做得再快，也会很快进入维护泥潭。
