# Harness Agent Docs Hub

这是这套文档的站点首页，用于后续通过 `MkDocs` 统一管理和发布。

如果你是第一次进入，先从下面三个入口选一个：

## 快速入口

### 1. 我想快速理解整体框架

优先读这几篇：

1. [01 Agent Foundations](core/01-agent-foundations.md)
2. [04 Tool Use, MCP And Runtime API](core/04-tooluse-mcp-and-runtime-api.md)
3. [06 Agent Product Engineering](core/06-agent-product-engineering.md)
4. [10 Native Python Agent Runtime](python-native/10-native-python-agent-runtime.md)
5. [17 Testing, Evals And Release](novel/17-testing-evals-and-release.md)

### 2. 我想直接用 Python 原生开工

优先读这几篇：

1. [13 Native Python Reference Implementation](python-native/13-native-python-reference-implementation.md)
2. [14 Native Python API Contracts](python-native/14-native-python-api-contracts.md)
3. [16 Native Python Code Walkthrough](python-native/16-native-python-code-walkthrough.md)
4. [22 Tool Design Cookbook](skills-tools/22-tool-design-cookbook.md)
5. [30 Workflow And State Machines](skills-tools/30-workflow-and-state-machines.md)

### 3. 我想做小说拆书 / 小说分析 Agent

优先读这几篇：

1. [07 Novel Analysis Agent Blueprint](novel/07-novel-analysis-agent-blueprint.md)
2. [15 Novel Agent Data And RAG Design](novel/15-novel-agent-data-and-rag-design.md)
3. [69 Novel Agent Ingestion Pipeline](novel/69-novel-agent-ingestion-pipeline.md)
4. [72 Novel Agent Character Arc Design](novel/72-novel-agent-character-arc-design.md)
5. [75 Novel Agent Eval Suite](novel/75-novel-agent-eval-suite.md)

## 推荐阅读方式

不要按编号从 1 读到 80。

推荐按下面顺序：

- `核心主线`
  从左侧导航的 `核心主线` 开始
- `当前任务所需专题`
  再进入 `Skills / Tools / MCP`、`RAG / Memory / Graph` 或 `平台与工程`
- `专项与验收`
  最后根据业务进入 `小说拆书专项`，并用 `79`、`80` 做评审和交付检查

## 主要分区说明

### 核心主线

最少需要掌握的 10 多篇文档，适合建立统一架构认知。

### Python 原生实现

面向不用成熟框架、自己实现 runtime 的路线。

### Skills / Tools / MCP

适合设计 action、skillkit、tool contract 和 runtime 扩展边界。

### RAG / Memory / Graph

适合做知识型 agent，尤其是小说分析、研究助理、长文档理解。

### 平台与工程

适合准备走向团队协作、部署、发布、可维护性的阶段。

### 小说拆书专项

适合把文档真正收敛到“小说智能分析”这一垂直产品。

## 常用入口

- [总索引与阅读地图](README.md)
- [Architecture Review Checklist](core/79-architecture-review-checklist.md)
- [Final Delivery Checklist](core/80-final-delivery-checklist.md)
- [Team Collaboration And Review](platform/47-team-collaboration-and-review.md)

## 后续如何使用

如果你们后面安装 `mkdocs`，可以直接使用：

```bash
mkdocs serve
```

或者构建静态站点：

```bash
mkdocs build
```

然后把 `site/` 暴露到外部即可。
