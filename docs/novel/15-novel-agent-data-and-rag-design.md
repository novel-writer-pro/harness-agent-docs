# 15. Novel Agent Data And RAG Design

这一章专门展开小说拆书 / 小说智能分析 agent 的数据设计与 RAG 设计。

目标是回答这些问题：

- 小说这种长叙事文本，数据层应该怎么建
- 普通 RAG 为什么不够
- 怎么做 chapter / scene / character / event / graph / citation
- 怎么把 retrieval 和 analysis 分开
- 怎么让结果更稳定、更可引用

## 15.1 先说结论

做小说分析 agent，最忌讳的是：

- 把整本书粗暴切块塞向量库
- 每次问题都只做向量召回
- 让模型自己“想出”人物关系和时间线

更合理的做法是：

- 文档结构化
- 多层摘要
- 多索引检索
- 图谱辅助
- citation-first 输出

一句话：

`小说分析不是普通 FAQ 检索，它更接近“叙事知识工程”。`

## 15.2 小说数据的 4 层结构

建议至少建立这 4 层。

### 第 1 层：原文层

保存最原始的文本和定位信息。

对象：

- `book`
- `chapter`
- `scene`
- `paragraph`

### 第 2 层：摘要层

建立分层摘要。

对象：

- `chapter_summary`
- `scene_summary`
- `volume_summary`
- `book_summary`

### 第 3 层：结构化知识层

对象：

- `character`
- `alias`
- `event`
- `location`
- `organization`
- `relationship`
- `theme`
- `motif`

### 第 4 层：分析产物层

对象：

- `character_arc_report`
- `timeline`
- `foreshadow_map`
- `theme_report`
- `style_report`

## 15.3 原文层怎么设计

### Book

字段建议：

- `book_id`
- `title`
- `author`
- `language`
- `source_type`
- `source_path`

### Chapter

字段建议：

- `chapter_id`
- `book_id`
- `index`
- `title`
- `text`
- `char_count`

### Scene

为什么要 scene：

- 很多分析粒度比 chapter 小
- 一章里可能有多个时空切换
- 角色关系和事件经常以 scene 为最小有效单位

字段建议：

- `scene_id`
- `chapter_id`
- `index_in_chapter`
- `start_offset`
- `end_offset`
- `text`

### Paragraph

如果你要做精准 citation，建议保留段落级定位。

字段建议：

- `paragraph_id`
- `scene_id`
- `index_in_scene`
- `text`

## 15.4 怎么做章节和场景切分

### 章节切分

通常靠：

- 标题规则
- 目录结构
- 正则
- 版式特征

### 场景切分

难点更大。

常见依据：

- 时空转换
- 叙事焦点转换
- 明显分隔符
- 角色群切换

### 最佳实践

先规则切，再让 LLM 做修正，不要全靠 LLM 直接切。

## 15.5 为什么普通向量 RAG 不够

小说分析有几个特殊问题。

### 问题 1：同一人物有多个称谓

例如：

- 本名
- 字
- 外号
- 代词

### 问题 2：关键事实分散在多个章节

例如：

- 角色成长线需要跨很多章节聚合

### 问题 3：问题常常不是“找一句话”，而是“找关系演变”

例如：

- 主角与导师关系如何变化

### 问题 4：很多问题是时间线问题

例如：

- 某伏笔何时出现、何时回收

这些都不是单次向量召回最擅长的。

## 15.6 推荐的检索架构

建议做“多路检索”，而不是只做一种。

### 1. Lexical Retrieval

例如 BM25。

适合：

- 精确关键词
- 人名地名
- 特定原句

### 2. Vector Retrieval

适合：

- 语义相近片段
- 情节描述相近

### 3. Summary Retrieval

先检索 chapter / scene summary，而不是原文全文。

适合：

- 跨章节问题
- 先缩小范围

### 4. Graph Retrieval

从关系图或事件图里找候选，再回原文取证。

适合：

- 关系变化
- 角色网络
- 时间线

### 推荐顺序

复杂问题建议：

1. 用 summary / graph 检索缩小范围
2. 再去原文层细取证据
3. 最后交给分析 skill

## 15.7 你应该建立哪些索引

### 原文片段向量索引

最基本。

metadata 至少包括：

- `book_id`
- `chapter_id`
- `scene_id`
- `paragraph_id`
- `speaker` 可选
- `character_mentions`

### 摘要索引

对：

- chapter summaries
- scene summaries

建立独立索引。

### 人物索引

存：

- 正名
- 别名
- 简介
- 关键章节

### 事件索引

事件对象也可以向量化和结构化并存。

### 关系图索引

图数据库或关系表都可以。

## 15.8 人物与别名归一

这是小说场景里最关键的工程问题之一。

### 为什么重要

如果人名归一做不好，后面所有：

- 检索
- 关系图
- 时间线
- 成长线

都会歪。

### 一个可行流程

1. 抽取所有人名候选
2. 聚类别名
3. 建立 canonical name
4. 保存 alias map
5. 每次检索前先做 query normalization

### alias map 示例

```json
{
  "林澈": ["阿澈", "林少爷", "他"],
  "苏晚": ["晚晚", "苏姑娘"]
}
```

当然代词映射不能一刀切，要结合局部上下文。

## 15.9 事件抽取与时间线

### Event 对象建议

- `event_id`
- `book_id`
- `chapter_id`
- `scene_id`
- `title`
- `description`
- `participants`
- `location`
- `preconditions`
- `consequences`
- `citations`

### 时间线建议

不要只让模型临时总结。

建议持久化：

- `event_order`
- `chapter_order`
- `estimated_story_time`

### 为什么

成长线、因果链、伏笔回收都依赖时间线。

## 15.10 人物关系图

### Relationship 对象建议

- `src_character_id`
- `dst_character_id`
- `relation_type`
- `polarity`
- `strength`
- `chapter_id`
- `scene_id`
- `evidence`

### relation_type 示例

- `family`
- `friend`
- `mentor`
- `enemy`
- `ally`
- `romantic`
- `suspicious`

### 图谱的用途

- 找关键人物
- 找关系变化
- 找阵营分布
- 支持复杂检索

## 15.11 分层摘要怎么做

### 为什么必须分层摘要

因为整本小说太长，不能每次都从原文全量分析。

### 推荐层级

- paragraph snippets
- scene summary
- chapter summary
- arc summary
- book summary

### 最佳实践

低层摘要尽量偏事实，高层摘要再做分析。

例如：

- scene summary：写发生了什么
- chapter summary：写本章推进了什么
- arc summary：写角色变化和主题推进

## 15.12 Query Planning

对小说问题，不建议直接“query -> retrieval -> answer”。

更好的做法是先做 query planning。

### 先判断问题类型

- 事实定位
- 关系分析
- 时间线分析
- 主题分析
- 风格分析

### 根据类型选 retrieval 路线

例如：

- 事实定位：词法 + 原文
- 关系分析：人物图 + 关键场景
- 时间线分析：事件索引 + 原文验证
- 主题分析：摘要索引 + 原文证据

## 15.13 Citation 设计

### citation 最少应包含

- `book_id`
- `chapter_id`
- `scene_id`
- `paragraph_id` 或 offset
- `quote` 或 excerpt

### 一个建议

先在低层 artifact 里保存 citation，再在最终答案里引用。

不要最后临时找引用。

## 15.14 RAG 的常见错误

### 错误 1：只索引原文，不索引摘要

会导致跨章节问题检索成本高。

### 错误 2：没有 metadata filter

会导致召回噪声高。

### 错误 3：不做 rerank

复杂问题下相关性不稳定。

### 错误 4：把检索结果直接交给最终生成，不做分析中间层

容易输出表面相关、缺少结构的答案。

### 错误 5：不保留 citation

导致不可解释。

## 15.15 一个推荐的数据处理流水线

### Offline Pipeline

1. 导入文本
2. 章节切分
3. 场景切分
4. 段落编号
5. 生成章节摘要
6. 抽取人物/事件/关系
7. 构建向量索引
8. 构建图谱
9. 生成高层摘要

### Online Query Pipeline

1. 识别问题类型
2. 规划 retrieval 路线
3. 从摘要 / 图谱 / 原文索引取证
4. 合并候选证据
5. 调分析 skill
6. 输出带 citation 的结果

## 15.16 适合你们的最小实现顺序

### 第 1 步

只做：

- chapter
- scene
- chapter_summary
- 原文向量索引

### 第 2 步

加：

- character extraction
- alias map
- relationship table

### 第 3 步

加：

- event extraction
- timeline
- arc analysis

### 第 4 步

再加：

- graph retrieval
- theme analysis
- style analysis

## 15.17 Eval 应该怎么贴着数据层做

### 原文层 eval

- 切章准确率
- 场景切分合理性

### 抽取层 eval

- 人物抽取 precision / recall
- alias 归一正确率
- 事件抽取一致性

### 检索层 eval

- hit@k
- citation correctness
- retrieval coverage

### 分析层 eval

- grounding
- consistency
- coverage
- abstention quality

## 15.18 本章结论

小说拆书 agent 的核心竞争力，不在于“写出多华丽的总结”，而在于：

- 数据结构是否合理
- 检索路径是否分层
- 人物/事件/关系是否被结构化
- citation 是否可靠
- analysis 是否建立在证据基础上

如果这层设计正确，后面的 agent 和 harness 都会稳定很多。
