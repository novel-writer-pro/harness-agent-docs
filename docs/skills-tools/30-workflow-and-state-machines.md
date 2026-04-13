# 30. Workflow And State Machines

workflow 是任务流，状态机是控制边界。

## 推荐状态

- created
- running
- waiting_for_tool
- waiting_for_approval
- paused
- completed
- failed

## 节点设计

- 输入明确
- 输出明确
- 可重试
- 可观测

## 反模式

- 一个节点做所有事
- 状态更新不持久化
