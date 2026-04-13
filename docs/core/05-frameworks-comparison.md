# 05. Frameworks Comparison

这一章不追求“列全世界所有框架”，而是抓住最常被拿来做 agent 的主流路线，并说明使用边界。

## 5.1 先看结论

如果你只需要一句话版结论：

- `OpenAI Agents SDK`：适合快速做规范的 agent 应用，原生 agent 概念清晰，和 OpenAI 生态衔接好。
- `Anthropic 原生 API / Claude 生态`：tool use 与消息结构很强，适合构建强调 reasoning 和工具使用的 agent。
- `LangChain + LangGraph`：生态最大，组件多，适合复杂 workflow 与实验，但需要较强工程控制能力。
- `LlamaIndex`：知识、文档、索引、检索能力强，适合 RAG 和文档型 agent。
- `Eino`：Go 生态中很值得关注，强调组件抽象、图编排、可靠性，更适合想在 Go 中严肃做 agent 的团队。
- `Semantic Kernel`：偏企业应用、插件化、Microsoft 生态友好，适合 .NET / Java 企业集成。

## 5.2 OpenAI Agents SDK

### 特点

- 原生围绕 `agent`、`handoff`、`tool`、`run` 等抽象设计
- 和 OpenAI API 配合自然
- 文档和概念相对统一
- 对构建“规范 agent 应用”很友好

### 适合场景

- 你希望快速构建 agent MVP
- 你用 OpenAI 模型为主
- 你需要结构清晰的 agent 编程模型

### 边界

- 如果你要极度定制底层 runtime，可能仍需要自己补很多外围系统
- 如果你是多模型、多 provider、强自定义平台路线，需要额外抽象

## 5.3 Anthropic 原生 API / Claude 生态

### 特点

- tool use 设计成熟
- assistant / user 内容块结构适合表达 tool 调用与结果
- 对长上下文、复杂 reasoning 场景很强
- MCP 与 Anthropic 社区联系紧密

### 适合场景

- reasoning-first agent
- coding agent
- 注重工具使用质量的 workflow

### 边界

- 你需要自己设计更多平台层能力
- 如果想做统一抽象，通常还要在上层再包一层 runtime

## 5.4 LangChain + LangGraph

### LangChain 的价值

- integrations 多
- 组件多
- 上手资源多
- 社区大

### LangGraph 的价值

- 把 agent 看作图和状态机
- durable execution
- human-in-the-loop
- 更适合长流程 agent

### 适合场景

- 你需要复杂 workflow
- 你愿意接受较高抽象复杂度
- 你想快速试多种架构

### 边界

- 生态大也意味着复杂度高
- 如果团队抽象能力一般，很容易把项目做成难维护拼装品
- 需要非常明确自己的边界，不要“见组件就接”

## 5.5 LlamaIndex

### 特点

- 强在数据接入、文档解析、索引、检索
- 对知识密集型 agent 非常友好
- 文档代理、多文档问答、图谱和高级检索能力很实用

### 适合场景

- 文档分析
- 知识助手
- 研究助理
- 小说分析、法律文书、财报分析等长文本场景

### 边界

- 如果你主要问题不是“知识组织”，而是复杂 runtime 编排，单用 LlamaIndex 不够
- 通常要和你自己的 workflow/runtime 配合

## 5.6 Eino

### 特点

- Go 语言生态
- 组件抽象清晰
- 强调可靠性、简洁性和 Go 风格
- 有 ADK、多 agent 编排和中断机制

### 适合场景

- 团队以 Go 为主
- 你希望在服务端高性能环境里做 agent
- 你希望框架更接近工程系统，而不是研究型实验箱

### 边界

- 社区体量和第三方资源不如 LangChain 大
- 某些前沿案例和第三方集成需要自己补

## 5.7 Semantic Kernel

### 特点

- Microsoft 生态友好
- 插件、planner、memory、agent 编排概念较强
- 企业系统集成感强

### 适合场景

- .NET / C# 团队
- 企业内部 copilots
- 需要与 Microsoft 体系深度结合

### 边界

- 对非 Microsoft 技术栈团队，迁移成本未必最优
- 某些体验不如 Python 生态灵活

## 5.8 一个很重要的判断框架

你不应该问“哪个框架最好”，而应该问：

- 我的核心难题是 `workflow` 还是 `knowledge`
- 我的主语言是 `Python`、`Go` 还是 `.NET`
- 我的产品是 `文档型`、`编码型` 还是 `多系统流程型`
- 我是先做 MVP，还是先做长期平台

## 5.9 推荐选型策略

### 路线 A：快速产品验证

- OpenAI Agents SDK 或 Anthropic 原生 API
- 自己补一点轻量 runtime
- 快速做通垂直场景

### 路线 B：复杂 workflow 产品

- LangGraph
- 自建 skillkit、eval、policy 层

### 路线 C：知识密集型产品

- LlamaIndex
- 自建 workflow / state / eval

### 路线 D：Go 工程化平台

- Eino
- 自建平台层与领域能力

### 路线 E：企业内部生态

- Semantic Kernel
- 强插件和企业系统接入

## 5.10 对你这种“想做 harness agent 开发工具”的建议

不要被某个框架绑死。

建议你的平台抽象层至少独立出：

- agent spec
- skill spec
- tool spec
- run spec
- trace spec
- eval spec

然后底层适配某个框架或 provider。

也就是说：

`框架是执行引擎，不应该成为你的产品模型。`

## 5.11 本章结论

主流框架的差异，不在于“能不能做 agent”，而在于它们分别更擅长：

- agent 原语
- tool use
- workflow 编排
- 知识检索
- 企业集成
- Go / Python / .NET 生态适配

对你来说，最重要的不是押一个框架，而是先定义自己的平台边界，再选择合适的执行引擎。
