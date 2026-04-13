# 03. Skills, Skillkit And Knowledge

这一章解决三个问题：

- skill 到底应该怎么定义
- skillkit 应该长成什么样
- 知识层和 skill 层如何分工

## 3.1 skill 不等于 prompt 文件

一个成熟的 skill 至少应包含以下要素。

### 1. 元数据

- `id`
- `name`
- `version`
- `owner`
- `domain`
- `tags`

### 2. 适用范围

- 处理什么任务
- 不处理什么任务
- 依赖哪些前置结果

### 3. 输入契约

- 输入字段
- 类型
- 是否必填
- 限制条件

### 4. 输出契约

- 输出结构
- 必须包含哪些结论
- 是否要引用证据
- 失败时如何表达不确定性

### 5. 分析方法

这部分才是很多人理解里的“prompt”。

但应该结构化为：

- 任务目标
- 分析步骤
- 注意事项
- 常见错误
- 输出风格

### 6. 推荐工具

skill 不一定自己调用工具，但它应声明：

- 推荐使用哪些 tools
- 先后顺序建议
- 禁止哪些工具

### 7. 评估标准

skill 应说明：

- 结果怎样算成功
- 容易出错的地方
- 主要的质量指标

## 3.2 一个 skill 的推荐文件结构

```text
skills/
  character_arc/
    skill.yaml
    prompt.md
    schema/
      input.json
      output.json
    examples/
      good_case_01.json
      bad_case_01.json
    tests/
      eval_cases.jsonl
```

其中：

- `skill.yaml` 放元数据和依赖
- `prompt.md` 放方法论说明
- `schema` 放输入输出契约
- `examples` 放示例
- `tests` 放评估样例

## 3.3 什么是 skillkit

skillkit 是支撑 skill 可工程化运行的一整套机制。

建议至少包含这些能力。

### Skill Registry

统一注册和发现 skill。

### Skill Loader

支持本地、远程、版本化加载。

### Skill Resolver

根据任务类型、上下文、用户目标选择 skill。

### Skill Runtime Adapter

把 skill 接到具体 runtime 上。

例如：

- 作为纯 prompt skill
- 作为 workflow step
- 作为 tool-enabled skill

### Skill Test Harness

对单个 skill 进行离线评估和回归。

### Skill Dependency Manager

记录 skill 依赖：

- tools
- prompts
- schemas
- resources
- sub-skills

## 3.4 skill 的几种类型

建议把 skill 分成下面几类。

### 1. Reasoning Skill

偏分析方法论。

例如：

- 情节冲突分析
- 代码 review
- 商业策略推演

### 2. Extraction Skill

偏结构化抽取。

例如：

- 人物实体抽取
- 事件抽取
- 标签分类

### 3. Workflow Skill

不是单次推理，而是一条执行流程。

例如：

- 对整本小说做章节摘要
- 对代码仓库做扫描、修复、测试、汇总

### 4. Presentation Skill

偏输出格式和风格。

例如：

- 写研究报告
- 输出学习卡片
- 写产品 PRD

## 3.5 skill 和知识层如何分工

这是很多项目后期崩掉的地方。

### skill 应该负责什么

- 任务方法
- 输出约束
- 推理策略

### 知识层应该负责什么

- 原始文档
- 结构化实体
- 索引
- 图谱
- 向量
- 证据定位

最重要的一条：

`不要把领域知识全部硬编码进 skill。`

例如小说分析：

- 人物表、关系表、事件链，应该放知识层
- 如何分析人物成长线，应该放 skill 层

## 3.6 skill 选择与路由

建议使用“显式路由优先”的策略。

### 显式路由

根据任务类型直接选 skill。

适合：

- 任务边界清晰
- 可预测
- 可控性要求高

### 模型路由

让模型判断用哪个 skill。

适合：

- 任务类型多
- 用户表达自然
- 可接受一定不稳定性

### 混合路由

推荐做法。

先用规则缩小范围，再让模型在候选 skill 中选。

## 3.7 小说拆书场景里的 skill 设计建议

可以至少拆成这些 skill。

### 文本预处理层

- 章节切分 skill
- 场景切分 skill
- 人名归一 skill

### 抽取层

- 人物抽取 skill
- 事件抽取 skill
- 关系抽取 skill
- 地点抽取 skill

### 分析层

- 角色成长线分析 skill
- 伏笔回收分析 skill
- 世界观分析 skill
- 叙事结构分析 skill
- 主题母题分析 skill

### 展示层

- 章节速读报告 skill
- 全书深度分析报告 skill
- 人物卡片生成 skill

## 3.8 skill 的质量指标

你需要给 skill 定义评估指标，否则无法演进。

### 抽取类 skill

- precision
- recall
- schema validity
- entity consistency

### 分析类 skill

- grounding quality
- citation correctness
- consistency
- coverage
- abstention quality

### 呈现类 skill

- readability
- completeness
- faithfulness
- format compliance

## 3.9 skill 设计的常见错误

### 错误 1：一个 skill 做所有事

结果一定是：

- prompt 冗长
- 难评估
- 难复用

### 错误 2：只写 prompt，不写 schema

结果是：

- 接口不稳定
- 下游难处理

### 错误 3：把工具逻辑写死在 prompt 里

结果是：

- runtime 无法治理
- 可观测性差

### 错误 4：skill 没有版本

结果是：

- 无法回归
- 无法比较新旧效果

## 3.10 本章结论

skill 的本质是任务方法论模块。skillkit 的本质是让这种方法论能够：

- 被注册
- 被发现
- 被组合
- 被执行
- 被评估
- 被演进

如果没有 skillkit，skills 很快就会退化成“到处都是 prompt 文件”的不可维护系统。
