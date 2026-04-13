# 28. Chunking And Indexing

分块质量直接影响 RAG 质量。

## 分块原则

- 语义完整优先
- 保留 metadata
- overlap 适度
- 不同层级做不同索引

## 索引建议

- 原文 chunk 索引
- scene/chapter summary 索引
- entity/event 索引

## 常见错误

- 只按固定字符切
- 不保留 chapter/scene id
