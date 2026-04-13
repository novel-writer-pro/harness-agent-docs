# 29. Reranking And Retrieval Eval

召回后不 rerank，复杂问题结果常常不稳。

## rerank 适用场景

- 候选较多
- 问题复杂
- 多章节问题

## eval 指标

- hit@k
- mrr
- recall@k
- citation correctness

## 实用建议

- 先做小规模人工评估集
- 检索错误和分析错误分开看
