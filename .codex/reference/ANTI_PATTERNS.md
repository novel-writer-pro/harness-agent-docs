# Anti Patterns

这份文件记录应尽量避免的典型反模式。

## 1. Prompt-as-System

把所有产品逻辑、状态、权限、流程都塞进系统 prompt。

问题：

- 难调试
- 难版本化
- 难评估

## 2. Chat-History-as-State

把聊天历史全文当唯一状态来源。

问题：

- 恢复不稳定
- 上下文膨胀
- 关键状态不可检索

## 3. One-Skill-Does-All

用一个 skill 处理所有任务。

问题：

- 边界混乱
- 测试困难
- 无法复用

## 4. One-Tool-Does-All

把很多行为包进一个万能 tool。

问题：

- schema 混乱
- 安全边界不清
- 难以监控

## 5. Retrieval-as-Magic

把所有结果质量问题都归咎于“检索不够强”。

问题：

- 忽略 workflow、state、skill、citation 的问题

## 6. Multi-Agent-Too-Early

在单 agent 还不稳定时强行上多 agent。

问题：

- 问题被放大
- 难定位根因

## 7. Eval-Too-Late

先做很多功能，最后才想到补 eval。

问题：

- 很难建立基线
- 版本演化不可控

## 8. Citation-at-the-End

先生成答案，最后再补引用。

问题：

- 容易错位
- 证据不真实

## 9. Framework-Shaped-Product

让产品架构完全长成某个框架的样子。

问题：

- 后续迁移难
- 核心概念被外部框架绑死

## 10. No Owner Area

一些模块没有明确 owner，例如 eval、retrieval、policy。

问题：

- 出问题时互相甩锅
- 长期不可维护
