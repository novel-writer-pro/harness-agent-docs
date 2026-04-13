# 18. Prompt And Skill Authoring Guide

Prompt 要短、稳、可验证。skill 要边界清楚、输入输出清楚、失败行为清楚。

## 写 prompt 的规则

- 系统提示只放稳定规则
- 业务分支逻辑放 runtime，不放 prompt
- 输出格式用 schema 约束
- 明确什么时候要引用证据
- 明确证据不足时要 abstain

## 写 skill 的规则

- 一个 skill 只负责一类任务
- skill 必须有输入输出 schema
- skill 必须列出推荐 tools
- skill 必须有至少 3 个 eval cases
- skill 必须版本化

## 推荐结构

```text
skill.yaml
prompt.md
input.json
output.json
examples/
tests/
```

## 常见错误

- 用一个 skill 包掉整个产品
- 用示例代替契约
- 只写 happy path
