# 47. Team Collaboration And Review

agent 平台开发要有清晰分工。

这一篇的目标不是讲组织学，而是回答一个实际问题：

`如果你们真的要按这套文档做一个 harness agent 系统，团队应该怎么分工，怎样协作，怎样评审，才不会做成一锅粥。`

## 47.1 先说结论

最常见的失败原因不是技术不够，而是边界不清。

典型表现：

- retrieval 问题被当成 prompt 问题修
- runtime 问题被当成模型能力问题修
- skill 改了但没人跑 eval
- 产品想加需求，但没有 owner 判断对 runtime 的影响

所以你们至少要把这几类 ownership 拆开。

## 推荐角色

- runtime owner
- retrieval owner
- skill owner
- eval owner
- product owner

如果团队更大，建议再增加：

- infra owner
- data owner
- frontend owner
- release owner

## review 重点

- 行为变化
- schema 兼容
- eval 结果

## 47.2 最小团队配置

如果你们现在是一个小团队，建议最少按这 5 个角色分工，哪怕一个人兼两角也没问题。

### 1. Product Owner

负责：

- 定义用户任务
- 定义 MVP 范围
- 定义完成标准
- 决定先做什么、不做什么

不负责：

- 直接决定 prompt 或 runtime 细节

关键交付物：

- 产品需求文档
- 任务定义
- 成功标准
- 用例列表

### 2. Runtime Owner

负责：

- agent spec
- run state machine
- tool dispatch
- policy / approval
- event / artifact / resume

不负责：

- 具体小说场景知识设计
- 文本标注本身

关键交付物：

- runtime 核心代码
- API 契约
- 状态机设计
- trace 规范

### 3. Retrieval Owner

负责：

- chunking
- indexing
- vector retrieval
- rerank
- graph retrieval
- citation grounding

不负责：

- 直接改业务 prompt 解决检索缺陷

关键交付物：

- ingestion pipeline
- 索引方案
- 检索评估报告
- retrieval debug case

### 4. Skill Owner

负责：

- prompt / skill spec
- 输出 schema
- skill 版本
- 场景化分析逻辑

不负责：

- 替 runtime 填业务逻辑漏洞

关键交付物：

- skill 文档
- skill tests
- skill eval cases
- prompt 版本说明

### 5. Eval Owner

负责：

- golden sets
- 离线 eval
- 回归流程
- 失败分类
- 指标报表

不负责：

- 拍脑袋认定“效果还行”

关键交付物：

- eval dataset
- eval runner
- 周期性质量报告
- failure taxonomy

## 47.3 中型团队建议角色

如果你们团队超过 6 人，建议拆成下面 8 个角色。

### Product Owner

负责方向、范围、优先级。

### Tech Lead / Architect

负责：

- 技术边界
- 模块划分
- 跨模块决策

### Runtime Owner

负责内核运行时。

### Retrieval / Data Owner

负责数据和知识层。

### Skill / Prompt Owner

负责任务方法论层。

### Eval / QA Owner

负责质量体系。

### Infra / Release Owner

负责部署、监控、发布、回滚。

### Frontend / UX Owner

负责：

- trace 展示
- approval 界面
- artifacts 呈现

## 47.4 每个角色最重要的边界

### Runtime Owner 的边界

一句话：

`Runtime owner 负责系统怎么运行，不负责系统该分析出什么文学结论。`

### Retrieval Owner 的边界

一句话：

`Retrieval owner 负责证据能不能被找到，不负责最后报告怎么写。`

### Skill Owner 的边界

一句话：

`Skill owner 负责分析方法和输出约束，不负责数据库和 queue。`

### Eval Owner 的边界

一句话：

`Eval owner 负责定义什么叫变好，不负责直接决定实现方案。`

### Product Owner 的边界

一句话：

`Product owner 负责任务价值和交付节奏，不负责替技术角色做底层设计。`

## 47.5 推荐的交付物清单

为了减少口头对齐，建议每个角色都有显式交付物。

### Product

- 用例清单
- 用户任务定义
- MVP 范围
- 验收标准

### Runtime

- API contract
- 状态机图
- event schema
- policy 配置

### Retrieval

- 数据模型
- 索引设计
- retrieval eval
- citation 设计

### Skill

- skill spec
- prompt version
- output schema
- skill eval cases

### Eval

- dataset
- golden set
- regression report
- failure analysis

### Infra

- 环境配置
- 监控项
- 发布清单
- 回滚方案

## 47.6 推荐协作节奏

### 每周一次产品与架构同步

参与者：

- product owner
- tech lead
- runtime owner
- retrieval owner
- skill owner
- eval owner

议题：

- 当前优先级
- 上周阻塞
- 当前质量问题
- 是否要调整范围

### 每周一次质量评审

参与者：

- skill owner
- retrieval owner
- eval owner
- product owner

议题：

- 新增 bad cases
- 失败分类变化
- prompt / retrieval / runtime 哪类问题最多

### 发布前评审

参与者：

- runtime owner
- eval owner
- infra owner
- product owner

议题：

- 回归是否通过
- 成本和时延是否可接受
- 回滚是否准备好

## 47.7 推荐的评审模板

每个重要改动都建议按下面 5 个问题过一遍。

### 1. 改动范围是什么

- prompt
- skill
- tool
- retrieval
- runtime
- policy

### 2. 预期行为变化是什么

不能只说“优化效果”。

要明确：

- 希望改善哪个指标
- 希望减少哪类失败

### 3. 风险是什么

例如：

- schema 不兼容
- cost 上升
- citation 变差
- 某类 case 退化

### 4. 如何验证

- unit tests
- integration tests
- eval set
- golden cases

### 5. 如何回滚

- 回滚 prompt 版本
- 回滚 skill 版本
- 回滚 tool schema
- 回滚 runtime release

## 47.8 不同阶段的团队重心

### 阶段 0-2

重心在：

- product owner
- runtime owner

因为先要把最小系统跑起来。

### 阶段 3-5

重心在：

- retrieval owner
- skill owner

因为开始进入小说分析核心能力。

### 阶段 6-7

重心在：

- eval owner
- skill owner
- retrieval owner

因为要把质量稳定下来。

### 阶段 8-9

重心在：

- runtime owner
- infra owner
- tech lead

因为要从产品走向平台化和可运营。

## 47.9 一个适合你们当前目标的具体分工

如果你们现在重点是：

- 原生 Python
- 小说拆书 agent
- 后续抽平台

我建议这样安排。

### 角色 A：Runtime / Platform

负责：

- `AgentSpec`
- `Run`
- `Event`
- `Artifact`
- `Runner`
- `ToolRegistry`
- `Policy`
- `Resume`

### 角色 B：Retrieval / Data

负责：

- 小说 ingestion
- chapter / scene / paragraph 模型
- embeddings
- vector index
- graph / timeline 数据层
- citation 定位

### 角色 C：Skill / Analysis

负责：

- chapter summary
- entity extraction
- character arc
- theme/style analysis
- 报告输出

### 角色 D：Eval / Quality

负责：

- golden set
- prompt/skill 回归
- retrieval eval
- failure analysis

### 角色 E：Product / UX

负责：

- 任务定义
- 报告样式
- 用户交互流程
- approval 和 trace 的展示需求

## 47.10 最需要避免的组织问题

### 问题 1：大家都在改 prompt

结果：

- 没人对 runtime 负责
- 没人对 retrieval 负责

### 问题 2：没有 eval owner

结果：

- 每次讨论都变成主观争论

### 问题 3：产品边界不清

结果：

- 什么都想做
- 没有 MVP

### 问题 4：retrieval 和 skill 相互甩锅

结果：

- 错误定位效率极低

## 47.11 一条最实用的原则

团队协作里最重要的一句判断是：

`谁定义质量，谁不直接定义实现；谁负责实现，谁必须接受显式评估。`

这句话能显著降低“既当运动员又当裁判”的问题。

## 47.12 本章结论

agent 项目要想稳定推进，最关键的不是多开会，而是：

- ownership 清楚
- 交付物清楚
- 评审方式清楚
- 不同阶段的重心清楚

如果这些边界不清，再好的模型和框架也会被组织混乱拖垮。
