# 17. Testing, Evals And Release

这一章专门回答一个经常被忽视的问题：

`你们怎么确认自己开发的 agent 是稳定的，并且能持续发布而不是越改越乱。`

很多团队会做：

- demo
- prompt 调优
- 少量手工验证

但不会做：

- system test
- eval regression
- release gate
- failure taxonomy

这会导致 agent 项目越来越不可控。

## 17.1 先说结论

你们至少要同时建设这 4 类测试：

- 单元测试
- 集成测试
- 评估测试
- 发布门禁测试

如果缺其中任意一类，后面都会出问题。

## 17.2 单元测试测什么

### 适合单测的对象

- schema 校验
- tool 参数校验
- state builder
- prompt renderer
- policy engine
- event emitter
- parser

### 不适合单测的对象

- 最终语言质量
- 大模型复杂推理效果

### 例子

#### Tool 参数校验

- 缺少必填字段时是否报错
- 非法 chapter_id 是否报错

#### Policy 测试

- 超步数是否拒绝
- 禁止的 tool 是否被拦截

## 17.3 集成测试测什么

集成测试重点测“模块之间能否正确协作”。

### 推荐覆盖

- run 创建到完成
- tool 调用链
- artifact 落盘
- event 写入
- resume
- approval

### 技术建议

优先用：

- mock model client
- fake tools
- 临时数据库

这样测试稳定且便宜。

## 17.4 Eval 测什么

eval 不等于测试。

测试关心：

- 系统能不能工作

eval 关心：

- 结果质量怎么样

### 对小说 agent 的 eval 推荐

- chapter summary coverage
- citation presence
- citation correctness
- character consistency
- event recall
- timeline consistency
- hallucination rate

## 17.5 测试数据集怎么组织

建议目录：

```text
evals/
  datasets/
    chapter_summary_dev.jsonl
    character_arc_dev.jsonl
    retrieval_dev.jsonl
  goldens/
  reports/
```

### case 设计建议

每条 case 至少包括：

- `task_type`
- `input`
- `expected`
- `tags`

### 不要只做 happy path

还要覆盖：

- 歧义问题
- 证据不足问题
- 边界人物
- 长链路问题

## 17.6 Golden Case

对高价值任务，建议保留一批 golden cases。

特征：

- 人工审核过
- 指标稳定
- 每次版本升级都跑

### 黄金样例适合什么

- 角色成长线
- 主题分析
- 关键人物关系变化

## 17.7 Failure Taxonomy

建议为 agent 错误建立统一分类。

### 推荐分类

- `schema_failure`
- `tool_selection_failure`
- `tool_argument_failure`
- `tool_runtime_failure`
- `retrieval_failure`
- `grounding_failure`
- `reasoning_failure`
- `consistency_failure`
- `policy_failure`
- `resume_failure`

### 为什么这很重要

因为它决定你们怎么修。

例如：

- retrieval failure 应优先改索引和 query plan
- reasoning failure 才考虑改 skill 或 prompt

## 17.8 离线 eval 的运行方式

### 最小流程

1. 加载 dataset
2. 逐条运行 agent
3. 收集 final artifact
4. 调 metric 计算
5. 输出 report

### report 最少包含

- 通过率
- 每项指标均值
- 失败 case 列表
- 失败分类统计

## 17.9 在线观测要看什么

上线后，建议至少监控：

- run 成功率
- 平均步数
- tool 调用次数
- approval 频率
- 平均延迟
- token 成本
- 空结果率
- 用户重试率

### 为什么要在线观测

离线好不代表线上好。

## 17.10 发布门禁怎么做

建议定义最低门槛。

例如：

- `schema_valid_rate >= 99%`
- `citation_present_rate >= 95%`
- `critical golden cases pass = 100%`
- `latency p95 <= 某阈值`

只有通过才允许发版。

## 17.11 Prompt / Skill / Tool 变更怎么发版

### Prompt 改动

也要版本化。

### Skill 改动

必须：

- 改版本号
- 跑 skill eval
- 跑 workflow regression

### Tool schema 改动

必须检查：

- 调用方是否兼容
- 老 artifact 是否还能解析

## 17.12 一条很重要的原则

任何影响 agent 行为的内容都应该进入变更管理：

- prompt
- skill spec
- tool schema
- policy
- workflow
- retrieval strategy

不要只把“代码”视作变更。

## 17.13 小说拆书场景的特别 release 建议

### 分开看 3 类质量

- 数据处理质量
- 检索质量
- 分析质量

### 为什么

因为同一个 bad case，可能根因完全不同：

- 切章错了
- alias map 错了
- retrieval 没召回
- 分析 skill 过度推断

## 17.14 一个推荐的 CI 流程

### PR 阶段

- lint
- unit tests
- integration tests
- small eval set

### 合并前

- golden cases
- critical workflow eval

### 发布前

- full eval suite
- latency / cost check

## 17.15 本章结论

agent 产品的稳定性，不是靠“换更强模型”获得的，而是靠：

- 测试体系
- eval 体系
- 失败分类
- 发布门禁
- 线上观测

这些工程动作，才是把 harness agent 做成产品的关键。
