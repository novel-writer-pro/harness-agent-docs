# 31. Multi-Agent Design

多 agent 不是默认更好。

## 适合多 agent 的情况

- 角色边界明确
- 子任务可并行
- 上下文太大

## 常见角色

- planner
- explorer
- worker
- reviewer
- verifier

## 最佳实践

- 明确 ownership
- 限制共享状态
- 单 agent 跑稳后再扩展
