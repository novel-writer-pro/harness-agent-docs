# Python Native Runtime

## 目标

不用 LangChain / LangGraph 作为核心 runtime，只用官方 API SDK + 自己的抽象。

## 最小对象

- `AgentSpec`
- `Run`
- `Event`
- `Artifact`
- `ToolSpec`
- `SkillSpec`
- `ModelAction`

## 最小模块

- `providers/`
- `runtime/runner.py`
- `runtime/tool_dispatcher.py`
- `runtime/policy_engine.py`
- `runtime/event_emitter.py`
- `stores/`
- `tools/registry.py`
- `skills/registry.py`

## 最小 run loop

1. 读取 run 和 agent
2. 构建 runtime state
3. 调模型
4. 解析成 `ModelAction`
5. 如果是 `tool_call`：
   校验 -> policy -> 执行 -> 写 event/artifact/state
6. 如果是 `final`：
   写 final artifact -> run completed
7. 如果出错：
   写 error -> run failed 或 paused

## ModelAction 统一抽象

建议统一成：

- `final`
- `tool_call`
- `state_update`
- `select_skill`
- `request_approval`

## 原生开发最关键的边界

- tool 做动作，不做 workflow
- workflow 决定步骤，不做知识存储
- policy 负责权限，不靠 prompt 控制
- state 负责恢复，不靠长对话恢复

## 最容易写歪的地方

- 把所有逻辑堆进 runner
- 用自由文本作为中间产物
- 不给 tool / skill 定 schema
- 不做 event
- 不做 artifact store

## 最小验收

- `POST /runs` 可创建任务
- 至少 1 个 tool 可被调用
- 至少 1 个 artifact 会被持久化
- 至少 1 次中断能 resume
