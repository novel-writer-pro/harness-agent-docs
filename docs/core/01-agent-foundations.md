# 01. Agent Foundations

## 1.1 先澄清几个最容易混淆的概念

很多团队把下面这些词混在一起用，这是后续设计失控的起点。

### LLM

语言模型本身。它负责：

- 理解输入
- 生成文本
- 做推理
- 选择工具

它不天然负责：

- 任务调度
- 状态持久化
- 权限治理
- 失败恢复
- 长周期任务管理

### Tool Use

让模型可以调用外部动作，例如：

- 搜索
- 数据库查询
- 文件读写
- 浏览器访问
- 调用内部 API

它解决的是“能做动作”，不是“能把事情做完”。

### Skill

一个 skill 不是“一个 prompt 文件”那么简单。更合理的理解是：

一个 skill 是某个任务子域的方法论封装。

例如：

- 小说人物关系分析 skill
- 代码 review skill
- PR 总结 skill
- 财务报表异常解释 skill

skill 应该包含：

- 任务定义
- 输入约束
- 输出结构
- 推荐工具
- 分析步骤
- 失败处理建议

### Skillkit

建议把 skillkit 理解为“skill 的工程化容器”。

它通常负责：

- skill 注册
- skill 元数据
- skill 版本
- skill 依赖的 tools / prompts / schemas / examples
- skill 测试与评估

如果只存一堆 markdown prompt，不叫 skillkit，那只是素材库。

### MCP

Model Context Protocol 是一种统一的接入协议，用来标准化暴露：

- tools
- resources
- prompts

MCP 的意义不是让 agent 更聪明，而是让外部能力接入更规范、更可复用。

### Harness Agent

建议使用下面这个定义：

`Harness Agent = 以任务为中心的 agent 运行时系统`

它通常负责：

- 任务对象
- workflow / state machine
- tool orchestration
- memory
- policy / approval
- trace / replay
- eval
- human-in-the-loop

一句话：

`Tool` 让 agent 能动手，`Harness` 让 agent 能稳定完成工作。

## 1.2 一个完整 agent 的层次

你可以把一个成熟 agent 系统拆成 8 层。

### 1. Intent Layer

负责把用户自然语言目标转成任务对象。

例子：

- 用户说：“帮我分析这本小说的角色成长线。”
- 系统转成任务：
  - type: `character_arc_analysis`
  - target_book: `xxx`
  - target_characters: `auto_detect`
  - output_format: `report_with_citations`

### 2. Planning Layer

负责决定任务应该如何分解。

例如：

- 找出主角候选
- 抽取关键事件
- 构建时间线
- 识别人物动机变化
- 生成结论并附证据

### 3. Skill Layer

负责“这类任务应该怎么做”。

例如：

- 角色成长线分析 skill
- 伏笔回收分析 skill
- 世界观设定抽取 skill

### 4. Tool Layer

负责调用动作。

例如：

- `retrieve_chapters`
- `extract_entities`
- `build_timeline`
- `query_graph`
- `write_report`

### 5. Workflow / Runtime Layer

负责：

- 执行顺序
- 中断
- 恢复
- 重试
- 子任务
- 并行
- 审批

### 6. Memory / State Layer

负责：

- 当前任务状态
- 历史运行状态
- 中间产物
- 摘要缓存
- 长期知识

### 7. Policy Layer

负责：

- 权限
- 成本控制
- 安全边界
- 模型选择
- 是否允许联网
- 是否允许执行写操作

### 8. Eval / Observability Layer

负责：

- 成功率
- 轨迹记录
- 错误分类
- 结果质量
- 稳定性回归

## 1.3 为什么很多 agent 项目最后做成了“聊天 demo”

因为它们只有前 4 层：

- LLM
- prompt
- tool use
- 少量 memory

但没有后 4 层：

- workflow
- state
- policy
- eval

所以它们的问题非常一致：

- 一旦流程变长就混乱
- 失败无法恢复
- 结果难以复现
- 无法进行工程化优化

## 1.4 什么叫“开发一个 agent 产品”，什么叫“开发一个 harness agent 开发工具”

两者不是一回事。

### 开发 agent 产品

例子：

- 小说拆书 agent
- 代码开发 agent
- 客服 agent
- 法务文档分析 agent

关注点：

- 某个具体领域任务做得好不好

### 开发 harness agent 开发工具

例子：

- 你们自己的 agent runtime
- skillkit 平台
- tool registry
- trace / replay 系统
- eval 平台
- agent packaging / deployment 工具

关注点：

- 如何让团队更快、更稳地开发出 agent 产品

前者是应用，后者是平台。

建议路径：

- 先做一个强场景应用
- 再把通用能力抽到平台层

不要反过来。先做平台，很容易做成抽象过度的空壳。

## 1.5 你真正应该掌握的核心能力

### 概念能力

- 任务建模
- 状态机
- 工作流编排
- 工具接口设计
- 检索增强生成
- 记忆分层
- 评估设计
- 权限控制

### 工程能力

- Python 或 Go 至少一门扎实
- API 设计
- JSON schema / OpenAPI
- 向量库与检索
- 队列与异步任务
- 数据建模
- 日志与观测
- 测试与回归

### 产品能力

- 明确用户任务边界
- 设计可解释输出
- 识别高风险场景
- 规划 human-in-the-loop 点
- 为 agent 定义完成标准

## 1.6 本章结论

如果你只记住一件事，就记住这个：

`Agent 不是一个更复杂的 Prompt，而是一个带状态、带动作、带边界、带评估的任务系统。`

后面所有章节，都是围绕这个定义展开。
