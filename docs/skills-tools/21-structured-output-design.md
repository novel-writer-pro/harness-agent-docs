# 21. Structured Output Design

没有结构化输出，就没有稳定系统。

## 推荐设计

- 用 Pydantic 定义输出
- 枚举字段尽量枚举
- 区分可空和缺省
- 输出里保留 `confidence` 和 `citations`

## 关键字段

- `answer`
- `reasoning_summary`
- `citations`
- `confidence`
- `abstained`

## 常见问题

- schema 太宽
- 输出嵌套过深
- 版本变更没有兼容层
