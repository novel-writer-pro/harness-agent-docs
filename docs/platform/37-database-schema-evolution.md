# 37. Database Schema Evolution

agent 平台数据库会持续演进。

## 原则

- JSON 字段与结构化字段结合
- 关键查询字段单独建列
- schema 变更可迁移

## 容易变的表

- runs
- events
- artifacts
- eval_results
