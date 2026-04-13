# 02. LLM Stack And Training

这一章回答两个问题：

- 你做 agent 产品时，到底要理解 LLM 底座到什么程度
- “训练模型”在 agent 产品里应该怎么看，哪些事情该做，哪些事情不该过早做

## 2.1 LLM 底座的分层

把 LLM 相关能力拆成 5 层最容易理解。

### 1. Base Model

预训练模型，提供通用语言能力。

它决定：

- 知识广度
- 推理上限
- 指令遵循上限
- 上下文窗口
- 多语言能力

### 2. Instruction Tuning

让模型学会“听指令”。

提升：

- 格式遵循
- 问答风格
- 任务对齐

### 3. Preference / Alignment

让模型更符合偏好、安全要求和输出习惯。

常见形式：

- RLHF
- DPO
- Constitutional style alignment

### 4. Post-Training For Domain

让模型更擅长某类领域。

可能方法：

- 持续预训练
- 领域指令微调
- 蒸馏
- 合成数据训练

### 5. Runtime Augmentation

这是做 agent 最常用的增强层。

包括：

- RAG
- tools
- memory
- system prompts
- skill routing
- workflow control

大多数 agent 产品的首要工作重点都在这一层，不是直接重训底座。

## 2.2 什么时候该关心训练，什么时候不该

### 不该优先训练的时候

如果你还没有这些东西，就不要先想着训练模型：

- 明确任务定义
- 稳定 workflow
- 可观测 trace
- 最小 eval 集
- 工具体系
- 检索体系

原因很简单：

你连问题是什么都没稳定下来，训练只会把混乱固化。

### 可以考虑训练的时候

当下面这些问题持续稳定出现时，可以考虑训练或蒸馏：

- 格式错误率高
- 特定任务风格不稳定
- 领域术语理解不足
- 工具选择经常偏离
- 成本过高，需要小模型承接固定子任务

## 2.3 对 agent 产品最有价值的“训练”通常是什么

不是从头训练大模型，而是下面这些更现实的工作。

### 1. 高质量任务数据构造

例如小说拆书场景：

- 章节摘要标注
- 人物关系标注
- 事件链标注
- 主题句标注
- 证据引用标注

这些数据的价值往往高于盲目微调。

### 2. Prompt / Skill 优化

把任务拆解为可评估的 skill。

例如：

- 角色抽取 skill
- 事件抽取 skill
- 冲突分析 skill
- 成长线总结 skill

### 3. 检索增强

把底座模型接上：

- 向量检索
- BM25
- hybrid retrieval
- graph retrieval
- summary cache

### 4. 蒸馏

用强模型生成高质量轨迹和标签，再训练小模型处理局部任务。

适合：

- 分类
- 信息抽取
- 风格化总结
- 格式化输出

### 5. 模型路由

不是所有任务都需要最强模型。

例如：

- 分类和抽取用小模型
- 复杂综合分析用大模型
- 最终报告润色用中型模型

这常常比训练更划算。

## 2.4 LLM API 层你必须理解的几个技术点

### 上下文窗口

大窗口不等于无脑塞上下文。

要掌握：

- chunking
- sliding window
- map-reduce
- hierarchical summarization
- retrieval first

### Structured Output

Agent 工程里，结构化输出非常重要。

至少要理解：

- JSON schema
- 类型约束
- 枚举
- 必填字段
- 错误恢复

### Streaming

流式输出不仅是体验问题，也关乎：

- 中间结果展示
- 长任务反馈
- 事件 trace
- 用户中断

### Tool Calling

必须理解：

- tool schema
- 参数校验
- 失败重试
- 多工具循环
- tool result 注入方式

### Multi-turn State

你不能把所有状态都寄托在消息列表里。

要区分：

- chat history
- task state
- knowledge memory
- execution trace

## 2.5 模型选择的实际建议

### 通用大模型适合什么

- 复杂推理
- 多步分析
- 跨章节综合总结
- 高质量自然语言输出

### 中小模型适合什么

- 信息抽取
- 分类
- 格式化转换
- 路由判断
- 批量预处理

### 开源模型适合什么

- 本地部署
- 成本敏感
- 数据合规敏感
- 可做蒸馏与私有优化

### 闭源模型适合什么

- 快速启动
- 复杂 reasoning
- 工具使用稳定性
- 更少的底层维护成本

## 2.6 做 agent 时常见的训练误区

### 误区 1：模型越强，agent 就越好

错。

如果 workflow、tool schema、state 管理混乱，再强的模型也会不稳定。

### 误区 2：先收一批数据 fine-tune 再说

错。

很多时候先做 eval 和 trace，收益更高。

### 误区 3：用 RAG 就不需要训练

也错。

某些稳定子任务完全适合蒸馏，例如：

- 实体抽取
- 章节标签
- 叙事结构分类

### 误区 4：系统 prompt 就是产品逻辑

错。

产品逻辑应尽量在 runtime、workflow、policy、tooling 中表达，而不是全压在 prompt 里。

## 2.7 给你的决策原则

如果你准备开发一个新的 agent 产品，按这个优先级投入：

1. 任务定义
2. eval 集
3. tool / workflow / state
4. 检索与知识结构
5. prompt / skill 迭代
6. 路由与蒸馏
7. 微调
8. 大规模模型训练

## 2.8 本章结论

对绝大多数 agent 产品来说，真正决定成败的不是“底座是否自己训练”，而是：

- 任务是否被正确定义
- 外部知识是否被正确组织
- actions 是否被约束
- runtime 是否可恢复
- eval 是否覆盖关键风险

训练是放大器，不是起点。
