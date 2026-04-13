# Common Patterns

这份文件记录推荐长期复用的常见模式。

## 1. Task Object Pattern

把用户需求转成显式任务对象，而不是只保留聊天文本。

适合：

- 需要持久化
- 需要恢复
- 需要评估

## 2. State Machine Pattern

把任务拆成显式节点和状态迁移。

适合：

- 长流程
- 可恢复执行
- 多阶段分析

## 3. Tool Contract Pattern

每个 tool 都定义稳定 schema、安全级别、结果摘要。

适合：

- 工具数量逐步增多
- 团队协作开发
- 后续需要审计和测试

## 4. Artifact-first Pattern

中间结果都沉淀为 artifact，而不是只留在对话里。

适合：

- 复杂分析
- 多阶段任务
- 需要 debug / replay

## 5. Summary Layer Pattern

长文本先做分层摘要，再做高层分析。

适合：

- 小说
- 研究资料
- 长文档知识库

## 6. Retrieval + Evidence + Analysis Pattern

先检索，再取证，再分析。

不要直接：

- query -> final answer

更合理：

- query -> retrieval -> evidence selection -> analysis -> report

## 7. Golden Set Pattern

对高价值任务保留一小批高质量人工样例，作为长期回归基线。

适合：

- 章节摘要
- 角色成长线
- 时间线分析

## 8. Layered Ownership Pattern

团队按 runtime / retrieval / skill / eval / product 分工。

适合：

- 跨模块开发
- 避免责任混乱

## 9. Narrow Tool Pattern

tool 尽量窄，不做“万能工具”。

好例子：

- `get_chapter`
- `search_passages`
- `get_event_timeline`

差例子：

- `analyze_novel_everything`

## 10. Decision + Checklist Pattern

重要变更先经过 compact 决策文档，再走短清单。

适合：

- 新功能
- runtime 变更
- skill 变更
- 发布前检查
