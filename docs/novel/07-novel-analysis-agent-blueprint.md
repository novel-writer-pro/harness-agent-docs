# 07. Novel Analysis Agent Blueprint

这一章把前面所有概念收敛到一个具体案例：

`小说拆书 / 小说智能分析 agent`

目标不是做“会写读后感的聊天机器人”，而是做一个：

- 能处理整本书
- 能给出结构化洞察
- 能引用原文证据
- 能恢复执行
- 能持续优化的产品

## 7.1 先定义产品目标

建议先限定 3 类核心任务，不要一下铺太大。

### 核心任务 1：章节级速读

输出：

- 剧情摘要
- 关键人物
- 关键冲突
- 情绪强度
- 伏笔线索

### 核心任务 2：人物成长线分析

输出：

- 角色初始状态
- 关键转折点
- 动机变化
- 关系变化
- 成长结论
- 对应证据章节

### 核心任务 3：全书结构分析

输出：

- 主线与支线
- 高潮与转折
- 叙事结构
- 主题母题
- 伏笔回收

## 7.2 数据层设计

### 原始数据

- txt / epub / pdf / html

### 解析后对象

- book
- volume
- chapter
- scene
- paragraph

### 抽取后对象

- character
- alias
- location
- event
- relation
- motif
- quote

### 中间产物

- chapter summary
- scene summary
- entity map
- timeline
- relation graph
- report sections

## 7.3 一个推荐的处理流水线

### Stage 1：Ingestion

步骤：

- 读入小说文本
- 标准化编码
- 识别章节边界
- 清理目录和噪声

### Stage 2：Document Structuring

步骤：

- 场景切分
- 段落编号
- 章节 metadata 生成

### Stage 3：Knowledge Extraction

步骤：

- 人物抽取
- 事件抽取
- 关系抽取
- 地点抽取
- 主题候选抽取

### Stage 4：Knowledge Storage

落库到：

- 文档库
- 向量索引
- 图数据库或关系表
- 摘要缓存

### Stage 5：Analysis Workflow

根据任务类型调用不同 skill：

- 角色成长线 skill
- 叙事结构 skill
- 世界观 skill
- 伏笔分析 skill

### Stage 6：Report Generation

输出：

- 结构化 JSON
- 人类可读报告
- citation 列表

## 7.4 建议的工具集

### 文本与检索工具

- `get_chapter`
- `search_passages`
- `retrieve_summaries`
- `get_scene_context`

### 图谱与关系工具

- `query_character_graph`
- `get_event_timeline`
- `find_relationship_changes`

### 报告工具

- `write_section`
- `merge_report`
- `generate_character_card`

### 系统工具

- `save_artifact`
- `load_artifact`
- `resume_stage`

## 7.5 这里为什么特别适合用 harness 思路

因为小说分析天然有这些特点：

### 长链路

从 ingestion 到报告生成不是一次 LLM 调用能完成的。

### 多阶段

抽取、检索、综合分析、报告生成是不同阶段。

### 强状态

处理中间产物很多，必须持久化。

### 强证据要求

必须能回到原文定位。

### 迭代性

今天先做章节摘要，明天再加人物图谱，后天再加主题分析。

这正是 harness 擅长的场景。

## 7.6 一个建议的 skill 体系

### 基础 skill

- chapter_summary
- scene_segmentation
- character_extraction
- event_extraction

### 中级 skill

- relation_analysis
- timeline_synthesis
- motif_tracking

### 高级 skill

- character_arc_analysis
- structure_analysis
- narrative_style_analysis

### 输出 skill

- report_writer
- citation_formatter
- executive_summary_writer

## 7.7 Memory 设计建议

建议分成 4 层。

### 1. Session Memory

本次用户会话内的上下文。

### 2. Task Memory

当前任务做到哪一步，中间产物有哪些。

### 3. Book Knowledge Memory

这本小说的结构化知识库。

### 4. Cross-Book Memory

跨小说的比较分析或风格模型。

## 7.8 Eval 应该怎么做

### 数据集层

抽一批有人工标注的数据：

- 章节摘要金标准
- 人物关系金标准
- 关键事件时间线

### 指标层

- citation accuracy
- entity consistency
- timeline consistency
- summary coverage
- hallucination rate

### 产品层

- 用户是否采纳结论
- 用户是否继续追问
- 用户是否需要大量手动修正

## 7.9 一个从 0 到 1 的最小版本

先做这个，不要一开始就上全功能。

### MVP 目标

- 支持导入一本小说
- 自动切章
- 生成每章摘要
- 做主要人物识别
- 回答带 citation 的基础问题

### V2

- 人物关系图
- 事件时间线
- 角色成长线

### V3

- 多本书对比
- 风格分析
- 写作辅助反馈

## 7.10 这能如何反向沉淀为你的 harness agent 开发工具

在做这个产品过程中，你会自然得到下面这些可抽象模块：

- ingestion pipeline
- skill registry
- workflow engine
- artifact store
- trace system
- eval harness
- tool registry
- knowledge adapter

这些就是你以后做通用 `harness agent 开发工具` 的地基。

## 7.11 本章结论

小说拆书 agent 是一个非常好的练兵场，因为它同时逼你解决：

- 长文本
- 检索
- 结构化抽取
- 多阶段 workflow
- 证据引用
- 评估

如果这个场景做稳了，你离通用 harness agent 平台就不远了。
