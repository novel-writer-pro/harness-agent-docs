# 35. Caching Strategies

缓存能显著提升稳定性和成本表现。

## 适合缓存的对象

- embeddings
- retrieval results
- summaries
- tool results
- eval reports

## 注意

- 缓存键要包含版本
- 重要输出要可失效
