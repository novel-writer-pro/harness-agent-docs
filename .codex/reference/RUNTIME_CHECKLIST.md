# Runtime Checklist

开始写或改 runtime 前，先过这张表。

## 对象

- `AgentSpec` 是否稳定
- `Run` 是否包含 `current_node` 和 `current_state`
- `Event` 是否统一
- `Artifact` 是否可持久化

## Run Loop

- 是否统一成 `ModelAction`
- 是否支持 `tool_call`
- 是否支持 `final`
- 是否有步数限制
- 是否有错误处理

## Tool

- 是否有 `ToolSpec`
- 是否有输入输出 schema
- 是否有安全级别
- 是否有 summary

## State / Resume

- 是否有 `current_state`
- 是否有 `context_summary`
- 是否能从节点恢复
- 是否不依赖全量消息恢复

## Policy

- 是否有 tool allowlist
- 是否有 max steps
- 是否有 max cost
- 是否有 approval 机制

## Observability

- 是否记录 model call
- 是否记录 tool call
- 是否记录 state change
- 是否记录 artifact created

## Eval

- 是否有最小测试集
- 是否有至少一组 golden cases
- 改动后是否能回归
