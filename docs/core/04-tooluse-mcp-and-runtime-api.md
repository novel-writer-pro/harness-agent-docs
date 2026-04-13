# 04. Tool Use, MCP And Runtime API

这一章讨论最工程化的部分：

- tool use 的 API 怎么设计
- MCP 适合放在哪一层
- runtime 需要有哪些接口

## 4.1 tool use 的本质

tool use 的本质不是“模型返回一个函数名”。

它真正要解决的是：

- 动作发现
- 参数生成
- 参数校验
- 执行动作
- 返回结果
- 处理失败
- 记录轨迹
- 将结果重新注入任务上下文

如果只做第一步和最后一步，中间没有约束，系统会非常脆弱。

## 4.2 一个好 tool 的设计标准

### 输入清晰

- 参数名稳定
- 类型清晰
- 含义明确
- 必填和可选分开

### 输出稳定

- 返回结构固定
- 成功与失败都结构化
- 不要返回一大段不可解析文本

### 幂等或可说明副作用

最好明确：

- 是否可重复调用
- 是否有写操作
- 是否会影响外部系统

### 可审计

- 调用了什么
- 参数是什么
- 谁调用的
- 调用是否成功

### 可限权

tool 需要带上权限元信息。

例如：

- `read_only`
- `write_fs`
- `network`
- `external_side_effect`

## 4.3 推荐的 tool schema

```json
{
  "name": "retrieve_chapters",
  "description": "Retrieve relevant chapters by semantic query and filters.",
  "input_schema": {
    "type": "object",
    "properties": {
      "book_id": { "type": "string" },
      "query": { "type": "string" },
      "chapter_ids": {
        "type": "array",
        "items": { "type": "integer" }
      },
      "top_k": { "type": "integer", "minimum": 1, "maximum": 20 }
    },
    "required": ["book_id", "query"]
  },
  "output_schema": {
    "type": "object",
    "properties": {
      "hits": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "chapter_id": { "type": "integer" },
            "score": { "type": "number" },
            "excerpt": { "type": "string" },
            "citation": { "type": "string" }
          },
          "required": ["chapter_id", "score", "excerpt"]
        }
      }
    },
    "required": ["hits"]
  },
  "safety": {
    "mode": "read_only",
    "approval_required": false
  }
}
```

## 4.4 tool result 为什么必须结构化

因为 tool result 不只是给模型看，还要给系统看。

tool result 需要被：

- trace 系统记录
- eval 系统分析
- workflow 系统判断下一步
- UI 层展示
- 缓存层复用

如果返回只有自然语言，就很难复用和治理。

## 4.5 MCP 在哪里有价值

MCP 适合做“统一接入层”。

它非常适合下面这些事情：

- 把内部系统能力标准化暴露给 agent
- 统一不同 tool provider 的接入方式
- 共享 prompt / resources / tools
- 降低多客户端接入成本

MCP 不适合替代：

- workflow engine
- state management
- business logic
- eval

一句话：

`MCP 是接线标准，不是调度中心。`

## 4.6 运行时必须有哪些 API

如果你要做自己的 harness agent 开发工具，我建议至少定义下面这些 API。

### Agent Definition API

管理 agent 的定义。

例如：

- 创建 agent
- 更新 agent
- 获取 agent 配置
- 版本管理

推荐对象：

- model
- default instructions
- tools
- skills
- workflow graph
- policies
- eval suites

### Run API

运行一个 agent 任务。

例如：

- `POST /runs`
- `GET /runs/{id}`
- `POST /runs/{id}/resume`
- `POST /runs/{id}/cancel`

### Event API

查看运行轨迹。

例如：

- `GET /runs/{id}/events`
- `GET /runs/{id}/trace`

### Artifact API

读取中间产物。

例如：

- 摘要
- 抽取结果
- 图谱
- 报告

### Eval API

对 agent 或 skill 执行评估。

例如：

- `POST /evals`
- `GET /evals/{id}`
- `GET /evals/{id}/report`

### Skill API

管理 skill。

例如：

- 注册 skill
- 获取 skill 版本
- 跑 skill 测试

### Tool Registry API

管理 tool / MCP endpoints。

例如：

- 列出工具
- 获取 schema
- 获取权限级别
- 健康检查

## 4.7 一套推荐的运行时事件模型

建议把运行过程记录成事件流，而不是最终只保留一条结果。

常见事件类型：

- `run_created`
- `input_received`
- `plan_generated`
- `skill_selected`
- `tool_call_requested`
- `tool_call_started`
- `tool_call_succeeded`
- `tool_call_failed`
- `approval_requested`
- `approval_granted`
- `state_updated`
- `artifact_created`
- `summary_generated`
- `run_completed`
- `run_failed`

事件化的好处：

- 容易 replay
- 容易调试
- 容易做产品分析

## 4.8 approval 和 policy 应该怎么嵌入 API

建议 policy 不要只写在 prompt 里，要作为运行时配置。

例如：

```json
{
  "policy": {
    "allowed_tools": ["retrieve_chapters", "query_graph", "write_report"],
    "blocked_tools": ["delete_book"],
    "requires_approval": ["publish_result", "external_post"],
    "max_tool_calls": 50,
    "max_cost_usd": 2.0,
    "max_runtime_seconds": 300
  }
}
```

approval 也需要事件化和状态化。

不能只在前端弹个窗，不入库。

## 4.9 runtime 的设计原则

### 原则 1：任务状态独立于消息历史

不要把 agent 状态全塞在对话消息中。

### 原则 2：tool 与 workflow 解耦

tool 做动作，workflow 决定什么时候做。

### 原则 3：能恢复比一次跑通更重要

真实生产环境里，中断是常态。

### 原则 4：每一步都尽量可观察

看不见，就无法优化。

### 原则 5：高风险动作必须可审批

越能自动执行，越要治理得清楚。

## 4.10 本章结论

tool use 是动作系统，MCP 是接入标准，runtime API 是 orchestration 的骨架。

如果你做 harness agent 开发工具，最先应该工程化的，不是“多炫的 UI”，而是：

- schema
- policy
- event
- state
- artifact
- eval

这些是你以后扩展所有能力的地基。
