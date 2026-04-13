# 58. Small Model Routing

不是所有步骤都需要最大模型。

## 适合小模型的任务

- query classify
- entity extraction
- simple validation
- rerank 辅助

## 设计

- 路由规则显式
- 失败可升级到大模型
