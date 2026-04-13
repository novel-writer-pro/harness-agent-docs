# Eval And Release Compact

## 先说结论

没有 eval，就不要说“agent 变好了”。

## 最少要有的 4 类验证

- unit tests
- integration tests
- offline eval
- release gate

## 最少指标

- schema valid rate
- citation presence
- citation accuracy
- success rate
- avg cost
- p95 latency

## Golden Cases

对高价值任务保留人工审核样例：

- 章节摘要
- 人物关系
- 角色成长线
- 时间线分析

## 失败分类

- schema failure
- retrieval failure
- tool failure
- workflow failure
- grounding failure
- reasoning failure

## 发布前必须确认

- 关键 eval 通过
- golden cases 通过
- trace 可查看
- cost 在阈值内
- 回滚路径清楚

## 最关键原则

任何影响行为的东西都应进入变更管理：

- code
- prompt
- skill
- tool schema
- policy
- retrieval strategy
