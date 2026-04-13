# 09. Papers And Projects

这一章列出推荐优先阅读的论文、官方文档和项目，并给出阅读目的。

## 9.1 先读官方文档，再读社区文章

原因很简单：

- 社区文章适合入门感受
- 官方文档更适合理解真实抽象和边界

## 9.2 Agent 思维基础

### ReAct

目的：

- 理解 reasoning + acting 的交替范式

链接：

- https://iclr.cc/virtual/2023/oral/12647

### Toolformer

目的：

- 理解模型与工具调用结合的训练思路

链接：

- https://arxiv.org/abs/2302.04761

### Reflexion

目的：

- 理解基于反馈的自我修正思想

链接：

- https://arxiv.org/abs/2303.11366

## 9.3 RAG 与知识组织

### RAG

目的：

- 理解检索增强生成的基础范式

链接：

- https://arxiv.org/abs/2005.11401

### Self-RAG

目的：

- 理解在生成过程中主动控制检索与反思

链接：

- https://arxiv.org/abs/2310.11511

### GraphRAG

目的：

- 理解图谱式检索对复杂知识分析的价值

链接：

- https://www.microsoft.com/en-us/research/project/graphrag/

## 9.4 Agent 运行时与框架

### OpenAI Agents SDK

目的：

- 理解现代 agent SDK 的核心抽象

链接：

- https://platform.openai.com/docs/guides/agents-sdk

### Anthropic Tool Use

目的：

- 理解 tool use 的消息结构和原生 API 设计

链接：

- https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use

### MCP Architecture

目的：

- 理解 MCP 的定位与 client-server 抽象

链接：

- https://modelcontextprotocol.io/docs/learn/architecture

### LangChain / LangGraph

目的：

- 理解大生态组件化和状态图式 workflow

链接：

- https://docs.langchain.com/

### LlamaIndex

目的：

- 理解知识密集型 agent 的数据组织与检索方式

链接：

- https://docs.llamaindex.ai/

### Eino

目的：

- 理解 Go 生态中的 agent 工程框架设计

链接：

- https://www.cloudwego.io/docs/eino/overview/

### Semantic Kernel

目的：

- 理解插件化和企业级 agent 集成思路

链接：

- https://learn.microsoft.com/semantic-kernel/overview/

## 9.5 评估与基准

### AgentBench

目的：

- 理解 agent 系统的评估难点

链接：

- https://arxiv.org/abs/2308.03688

### tau-bench

目的：

- 理解真实任务导向的 agent benchmark 思路

链接：

- https://arxiv.org/abs/2406.12045

## 9.6 工程化思维

### DSPy

目的：

- 理解如何把 prompt 工程转为可编程、可优化的模块

链接：

- https://dspy.ai/

## 9.7 你应该怎么读这些资料

推荐顺序：

1. ReAct
2. RAG
3. Anthropic Tool Use
4. MCP
5. OpenAI Agents SDK
6. LangGraph
7. LlamaIndex
8. Eino
9. AgentBench / tau-bench
10. DSPy

## 9.8 一条学习原则

每读一篇或一个文档，都问自己 3 个问题：

1. 它解决的核心问题是什么
2. 它没有解决什么
3. 它在我的平台里应该处于哪一层

如果你回答不出来，就说明还没有真正理解。

## 9.9 本章结论

不要把论文当神话，也不要把框架当答案。

对你最有价值的，不是背框架名字，而是建立这条映射关系：

- 论文提供思路
- 框架提供实现方式
- 你的平台提供边界和产品化落地
