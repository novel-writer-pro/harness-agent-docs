# 06. Agent Product Engineering

这一章讨论如何真正把 agent 做成产品，而不是 demo。

## 6.1 产品级 agent 和 demo 级 agent 的区别

demo 级 agent 常见特征：

- 一个聊天框
- 一个系统 prompt
- 几个 tools
- 成功案例能演示

产品级 agent 常见特征：

- 明确任务边界
- 稳定输入输出契约
- 可恢复运行
- 有权限治理
- 有 trace
- 有评估
- 有回归
- 有成本控制

## 6.2 产品设计时必须先定义的 7 件事

### 1. 用户任务

不是“用户想和 AI 聊天”，而是：

- 用户到底要完成什么工作

### 2. 完成标准

定义：

- 什么叫完成
- 什么叫部分完成
- 什么叫失败

### 3. 风险边界

例如：

- 会不会误删数据
- 会不会编造结论
- 会不会输出不带证据的判断

### 4. 人工介入点

哪些步骤必须人工确认。

### 5. 中间产物

agent 不应该只产出最终答案，还应产出：

- 计划
- 检索结果
- 分析表
- 风险点
- 引文
- 报告

### 6. 评估指标

至少定义：

- correctness
- grounding
- consistency
- latency
- cost

### 7. 演进路径

先做哪部分自动化，后做哪部分自治。

## 6.3 运行时设计清单

如果你们要做产品，推荐至少实现下面这些运行时能力。

### Run State

- created
- running
- waiting_for_tools
- waiting_for_approval
- paused
- resuming
- completed
- failed
- cancelled

### Artifact Store

保存：

- 摘要
- 表格
- 检索结果
- 报告
- JSON 抽取结果

### Trace Store

保存：

- 消息
- tool 调用
- 状态变化
- 成本
- 错误

### Memory Store

分层存：

- 会话记忆
- 任务记忆
- 用户偏好
- 长期知识

### Policy Engine

控制：

- tool 许可
- provider 许可
- 预算
- 超时
- 人工审批

## 6.4 eval 体系应该如何建设

推荐拆成 4 层。

### 1. Unit Eval

评估单个 skill 或单个 tool wrapper。

### 2. Workflow Eval

评估整条任务链路。

### 3. Regression Eval

每次修改后跑固定测试集。

### 4. Shadow / Online Eval

实际流量下的观测和对比。

## 6.5 最关键的指标

### 结果质量

- 准确性
- 覆盖度
- 引用可信度
- 一致性

### 系统质量

- 成功率
- 中断恢复率
- 工具错误率
- 平均时延
- 平均成本

### 产品质量

- 用户采纳率
- 人工修改率
- 用户重试率

## 6.6 agent 产品的常见失败模式

### 失败模式 1：需求过宽

“什么都能做”的 agent，最后通常什么都做不好。

### 失败模式 2：把所有逻辑塞进 prompt

会导致：

- 难调试
- 难迁移
- 难评估

### 失败模式 3：没有证据链

尤其对分析型 agent，结论没有 citation，产品可信度很低。

### 失败模式 4：忽略失败恢复

长流程产品必须支持 resume。

### 失败模式 5：没有回归集

你永远不知道“变好了”还是“只是换了一个风格”。

## 6.7 未来扩展要提前考虑哪些点

如果你希望未来把一个单场景 agent 扩成平台，前期最好把下面这些接口留好。

### 抽象出 Agent Spec

不要把 agent 配置散落到代码里。

### 抽象出 Skill Spec

让 skill 可注册、可版本化。

### 抽象出 Tool Spec

让 tool 的 schema、安全级别、依赖清晰。

### 统一 Event / Trace 模型

后面做 replay、eval、调试都会依赖它。

### 独立 Artifact Layer

方便后续加入：

- cache
- indexing
- audit
- export

## 6.8 你们做自己平台时的建议

建议将平台拆成 3 层。

### Agent App Layer

放具体产品：

- 小说分析
- 代码开发
- 研究助理

### Agent Runtime Layer

放：

- 执行
- 状态
- 事件
- policy
- tool dispatch

### Agent Platform Layer

放：

- skillkit
- tool registry
- eval system
- deployment
- observability

这样以后既能做产品，也能做平台。

## 6.9 本章结论

做 agent 产品，必须像做软件产品一样思考：

- 明确任务
- 明确边界
- 明确状态
- 明确失败
- 明确质量

只有这样，harness agent 才能真正发挥价值。
