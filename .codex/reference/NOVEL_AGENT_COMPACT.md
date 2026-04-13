# Novel Agent Compact

## 场景目标

小说拆书 / 小说智能分析 agent 不是“写读后感”，而是：

- 能读整本书
- 能结构化分析
- 能回到原文取证
- 能输出 citation

## 最小数据层

### 原文层

- book
- chapter
- scene
- paragraph

### 摘要层

- scene summary
- chapter summary
- book summary

### 结构化层

- character
- alias
- event
- relation
- timeline

## 最小流水线

1. ingestion
2. chapter split
3. scene split
4. summary
5. entity extraction
6. event extraction
7. retrieval
8. analysis
9. report

## 必须优先做好的几件事

- chapter / scene 定位
- alias resolution
- citations
- event timeline

## 不要一开始就做

- 全自动审美分析
- 多书比较
- 超复杂多 agent
- 只靠向量检索解决所有问题

## 推荐的最小 tool

- `get_chapter`
- `search_passages`
- `retrieve_summaries`
- `get_event_timeline`
- `write_report_section`

## 推荐的最小 skill

- `chapter_summary`
- `character_extraction`
- `event_extraction`
- `character_arc`

## 最小质量要求

- 关键结论有 citation
- 人物别名能归一
- 能输出简单角色成长线
- 证据不足时能 abstain
