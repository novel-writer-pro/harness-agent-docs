# Future Extension Roadmap

这份文件记录后续开发和延伸思路，方便长期扩展时对齐方向。

## 第一层扩展：把当前小说场景做稳

目标：

- chapter / scene / paragraph 稳定
- alias resolution 稳定
- timeline 稳定
- citations 稳定
- 角色成长线稳定

这层没做稳，不建议扩平台能力。

## 第二层扩展：从单产品抽平台能力

可抽出的通用模块：

- agent spec
- skill registry
- tool registry
- runtime state machine
- event / artifact system
- eval harness

目标：

- 让第二个 agent 不需要复制大量旧代码

## 第三层扩展：更复杂的 retrieval 能力

可扩方向：

- hybrid retrieval
- graph retrieval
- better reranking
- memory cache
- evidence compression

适用时机：

- 当前 retrieval 明显成为瓶颈

## 第四层扩展：更多 agent 模式

可扩方向：

- planner / worker / reviewer
- background agents
- task decomposition
- specialized subagents

适用时机：

- 单 agent 已经稳定
- 任务确实存在自然分工

## 第五层扩展：更强评估体系

可扩方向：

- online eval
- rubric-based eval
- pairwise comparison
- cost-aware eval
- failure clustering

适用时机：

- 版本迭代频率变快
- 团队规模上升

## 第六层扩展：模型优化

可扩方向：

- small model routing
- distillation
- domain fine-tuning
- structured extractor models

适用时机：

- 成本成为核心问题
- 固定子任务足够稳定

## 第七层扩展：产品形态延伸

在小说分析之外，未来可以延伸到：

- 写作辅助
- 研究助理
- 长文档分析
- 代码仓库分析
- 多文档比较分析

前提：

- 当前平台抽象必须足够通用

## 不建议过早做的方向

- 无边界通用 agent
- 过度复杂多 agent 编排
- 没有 eval 基础上的模型训练
- 没有 citation 基础上的审美生成

## 每次扩展前要回答的 5 个问题

1. 当前瓶颈到底在哪一层
2. 新能力是否有明确用户价值
3. 是否已有最小验证路径
4. 会引入什么复杂度
5. 如果失败，如何回退
