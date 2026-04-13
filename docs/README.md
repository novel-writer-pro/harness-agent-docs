# 阅读管理

这份文档现在作为 `MkDocs` 站点里的阅读管理页使用，不再承担所有内容索引的职责。

如果你想快速进入正确的文档，请按下面方式使用。

## 先看首页

- [站点首页](index.md)

首页适合：

- 第一次进入项目
- 不确定从哪里开始
- 想按目标选择阅读路径

## 4 条最常用阅读路径

### 1. 快速理解整体框架

1. [01 Agent Foundations](core/01-agent-foundations.md)
2. [04 Tool Use, MCP And Runtime API](core/04-tooluse-mcp-and-runtime-api.md)
3. [06 Agent Product Engineering](core/06-agent-product-engineering.md)
4. [10 Native Python Agent Runtime](python-native/10-native-python-agent-runtime.md)
5. [79 Architecture Review Checklist](core/79-architecture-review-checklist.md)

### 2. 直接用 Python 原生开发

1. [13 Native Python Reference Implementation](python-native/13-native-python-reference-implementation.md)
2. [14 Native Python API Contracts](python-native/14-native-python-api-contracts.md)
3. [16 Native Python Code Walkthrough](python-native/16-native-python-code-walkthrough.md)
4. [22 Tool Design Cookbook](skills-tools/22-tool-design-cookbook.md)
5. [30 Workflow And State Machines](skills-tools/30-workflow-and-state-machines.md)

### 3. 做小说拆书 / 小说分析 Agent

1. [07 Novel Analysis Agent Blueprint](novel/07-novel-analysis-agent-blueprint.md)
2. [15 Novel Agent Data And RAG Design](novel/15-novel-agent-data-and-rag-design.md)
3. [69 Novel Agent Ingestion Pipeline](novel/69-novel-agent-ingestion-pipeline.md)
4. [72 Novel Agent Character Arc Design](novel/72-novel-agent-character-arc-design.md)
5. [75 Novel Agent Eval Suite](novel/75-novel-agent-eval-suite.md)

### 4. 做评估、质量和交付

1. [17 Testing, Evals And Release](novel/17-testing-evals-and-release.md)
2. [33 Observability And Tracing](platform/33-observability-and-tracing.md)
3. [64 Failure Analysis Playbook](debugging/64-failure-analysis-playbook.md)
4. [79 Architecture Review Checklist](core/79-architecture-review-checklist.md)
5. [80 Final Delivery Checklist](core/80-final-delivery-checklist.md)

## 目录分区

- `core/`
  概念、总览、实践路线、检查清单
- `python-native/`
  原生 Python runtime 与实现主线
- `skills-tools/`
  skills、tool contract、workflow、MCP
- `rag-memory/`
  memory、context、retrieval、graph
- `platform/`
  观测、部署、协作、发布、运维
- `debugging/`
  prompt、tool、workflow、failure 诊断
- `novel/`
  小说拆书专项

## 维护建议

后续新增文档时，建议优先遵守这两个原则：

- 按主题目录放置，不再把 Markdown 堆在 `docs/` 根目录
- 先更新 `mkdocs.yml` 导航，再考虑是否需要补首页入口

## 使用方式

本地预览：

```bash
pip install -r requirements-docs.txt
mkdocs serve
```

构建站点：

```bash
mkdocs build
```
