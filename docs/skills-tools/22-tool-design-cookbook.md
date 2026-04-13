# 22. Tool Design Cookbook

tool 设计目标是窄、稳、可审计。

## 好 tool 的特征

- 单一职责
- 明确 schema
- 明确副作用
- 明确超时
- 结果结构化

## 常见 tool 类型

- retrieval tool
- file read tool
- db query tool
- graph query tool
- report write tool

## 设计建议

- 高风险 tool 支持 dry-run
- 重要 tool 返回 summary
- tool 输入名和业务词汇一致
