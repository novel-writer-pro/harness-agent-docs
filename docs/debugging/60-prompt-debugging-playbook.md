# 60. Prompt Debugging Playbook

调 prompt 前先判断根因是不是 prompt。

## 排查顺序

1. retrieval 对不对
2. tool 结果对不对
3. state 对不对
4. 输出 schema 对不对
5. 最后才改 prompt

## 好做法

- 对比 old/new prompt
- 用固定 eval 集
