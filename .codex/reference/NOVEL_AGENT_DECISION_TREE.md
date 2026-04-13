# Novel Agent Decision Tree

这份文件帮助你在小说拆书场景里快速判断“该怎么做”。

## 问题 1：当前任务属于哪一类

### A. 事实定位

例如：

- 某角色第一次出场在哪一章
- 某事件发生在哪些章节

优先：

- lexical retrieval
- original passages
- citation-first

### B. 关系分析

例如：

- 主角和导师关系如何变化

优先：

- relation graph
- key scenes
- original evidence

### C. 时间线分析

例如：

- 某伏笔何时出现，何时回收

优先：

- event timeline
- chapter summaries
- original passages for validation

### D. 角色成长线

例如：

- 某角色经历了哪些关键转变

优先：

- chapter/scene summaries
- event timeline
- relation changes
- citation synthesis

### E. 主题/风格分析

例如：

- 宿命主题如何被强化
- 作者对白风格如何

优先：

- summary retrieval
- motif candidates
- representative passages

## 问题 2：当前问题证据是否足够

### 足够

- 进入分析 skill

### 不足

- 扩大 chapter 范围
- 补 summary retrieval
- 补 timeline / graph retrieval
- 必要时 abstain

## 问题 3：当前问题最应该优化哪一层

### 引文找不到

优先看：

- chunking
- metadata
- lexical retrieval

### 角色混淆

优先看：

- alias resolution
- entity normalization

### 时间顺序错乱

优先看：

- event extraction
- timeline persistence

### 结论泛泛而谈

优先看：

- skill design
- output schema
- evidence selection

### 成本太高

优先看：

- summary layer
- cache
- smaller model routing

## 问题 4：什么时候适合加更复杂的能力

### 可以加 theme/style 分析，当且仅当：

- chapter / scene 结构稳定
- citation 稳定
- entity / event 基本稳定

### 可以加多书比较，当且仅当：

- 单书分析质量稳定
- cross-book schema 定义清楚

### 可以加写作辅助，当且仅当：

- 分析能力稳定
- 生成能力和分析能力被清楚分层
