# 26. Retrieval Pipeline Patterns

RAG 不只是一个向量检索调用。

## 常见流水线

- query normalize
- retrieve
- rerank
- compress
- synthesize

## 适合场景

- FAQ：词法 + 向量
- 文档分析：摘要索引 + 原文证据
- 小说分析：摘要 + 图谱 + 原文

## 关键指标

- hit@k
- citation accuracy
- recall
