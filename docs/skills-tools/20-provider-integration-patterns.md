# 20. Provider Integration Patterns

provider 集成要统一抽象，不要让业务层知道厂商差异。

## 最小抽象

- `respond`
- `stream`
- `tool_call`
- `usage`
- `error mapping`

## 最佳实践

- provider 输出统一成 `ModelAction`
- 统一 token/cost 统计
- 显式超时与重试
- 区分 provider error 和 model behavior error

## 切换策略

- 主模型
- fallback 模型
- 小模型做路由和抽取
