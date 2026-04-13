# Agent Product Guide

## 目标

开发 agent 产品时，优先把它当成一个任务系统，而不是聊天人格。

## 最重要的 8 层

1. intent
2. planning
3. skills
4. tools
5. workflow / runtime
6. memory / state
7. policy / approval
8. eval / observability

缺少后 4 层，基本就只是 demo。

## 开发顺序

1. 定义任务边界
2. 定义完成标准
3. 定义输入输出 schema
4. 定义 tool contract
5. 定义 workflow / state
6. 定义 eval
7. 再去优化 prompt / retrieval / model routing

## 产品开发核心原则

- 不要先问 prompt 怎么写，先问任务怎么流转
- 不要把产品逻辑写死在 prompt 里
- 不要把所有状态放在消息历史里
- 不要没有 eval 就频繁调 prompt
- 不要在没做稳单 agent 前急着上多 agent

## 适合当前项目的路线

- 第一阶段：
  做小说拆书 agent
- 第二阶段：
  抽 skillkit、tool registry、eval harness
- 第三阶段：
  演化成自己的 harness agent 开发工具

## 判断做得是否正确

- run 能恢复
- tool 调用可追踪
- 输出可引用证据
- skill 可版本化
- prompt / skill / retrieval 改动可回归
