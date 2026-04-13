# 34. Cost Latency Optimization

agent 产品必须同时管成本和延迟。

## 方法

- 小模型做路由
- 摘要替代长上下文
- cache 常用 artifacts
- 限制不必要的 tool loop

## 指标

- p50/p95 latency
- avg cost per run
- tool calls per run
