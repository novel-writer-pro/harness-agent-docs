# 12. Python Best Practices

这一章聚焦“怎么把事情做稳”，不是再讲概念。

## 12.1 先给一套总体原则

### 原则 1：先结构化，再智能化

如果一个对象能结构化，就不要只用自然语言描述。

### 原则 2：先可恢复，再可自治

长任务先解决 resume，再考虑更强自治。

### 原则 3：先可评估，再可优化

没有 eval 的优化，基本都不可靠。

### 原则 4：先单 agent 跑稳，再多 agent

很多团队过早上多 agent，只会把问题变复杂。

### 原则 5：把模型当组件，不要当系统本身

真正的系统是 runtime，不是模型。

## 12.2 Python 代码层最佳实践

### 1. 用 Pydantic 定义所有关键边界

建议至少定义这些 schema：

- run request
- run state
- tool input/output
- skill input/output
- artifact
- event
- eval result

### 2. 尽量把业务逻辑从 prompt 中剥离

例如：

- 任务分支逻辑写在 workflow
- 权限写在 policy engine
- 格式约束写在 schema
- 引用规则写在 output contract

### 3. 区分 pure function 和 side effect

例如：

- 文本切分、摘要合并、schema 校验属于 pure function
- 发请求、写数据库、执行 tool 属于 side effect

把两者分开后：

- 更好测
- 更好复用

### 4. 统一错误模型

不要到处抛任意字符串异常。

推荐最少区分：

- `ModelError`
- `ToolError`
- `ValidationError`
- `PolicyError`
- `ApprovalError`
- `RuntimeStateError`

### 5. 重要操作加 idempotency key

特别是：

- 生成 artifact
- 外部写入
- 计费相关操作

## 12.3 Tool Use 最佳实践

### Tool 尽量窄而稳

不要做：

- `analyze_everything`

建议做：

- `search_passages`
- `get_character_profile`
- `get_event_timeline`
- `write_report_section`

### Tool 结果永远结构化

即使内部可以带文本，也要外包一个结构。

### Tool 要有 dry-run 能力

对于高风险 tool，很有价值。

### Tool 需要显式安全级别

例如：

- `read_only`
- `internal_write`
- `external_side_effect`

## 12.4 Skill 设计最佳实践

### skill 保持单一职责

一个 skill 负责一类稳定任务。

### skill 要配测试集

没有测试集的 skill，很快会失控。

### skill 要配失败样例

除了 good case，还要有：

- bad case
- edge case
- abstain case

### skill 版本化

不版本化，就做不了回归。

## 12.5 Memory 与 RAG 最佳实践

### 不要把聊天历史当 memory 全部

memory 至少分层：

- message memory
- task memory
- artifact memory
- knowledge memory

### 检索优先于长上下文硬塞

先 retrieve，再 synthesize。

### 对长文本做分层摘要

例如小说：

- 段落摘要
- 场景摘要
- 章节摘要
- 卷摘要
- 全书摘要

### citation 一开始就设计进去

不是最后再补。

## 12.6 Eval 最佳实践

### 每个核心能力都有最小测试集

例如：

- 章节摘要
- 人物抽取
- 时间线构建
- 成长线分析

### 同时做离线和在线观测

离线看可重复性，在线看真实表现。

### 不只评估答案，也评估过程

例如：

- tool 选择是否合理
- tool 调用次数是否过多
- 是否引用了正确章节

## 12.7 小说拆书 agent 的特别建议

### 1. 人名归一要早做

小说里别名、称谓、代词非常多。

### 2. 时间线必须单独建模

不能只靠 LLM 在脑子里“理解顺序”。

### 3. 引用要保留原文定位

至少要保留：

- chapter_id
- scene_id
- paragraph_id 或 offset

### 4. 区分事实分析和审美分析

事实分析要强 grounding，审美分析可以更开放。

### 5. 允许“不确定”

证据不足时，系统应能 abstain。

## 12.8 原生开发时的项目管理建议

### 第一步先做 spec

先写：

- agent spec
- tool spec
- skill spec
- run state spec

### 第二步做最小 run loop

不是先做 UI。

### 第三步做 trace

没有 trace，后面会非常痛苦。

### 第四步做 eval

越晚做越难补。

### 第五步再扩展平台化能力

例如：

- 多 agent
- 插件系统
- 可视化编排

## 12.9 判断你们是否走在正确方向上的几个信号

### 好信号

- 改一个 skill 能跑回归验证
- 一个 run 中断后能恢复
- tool 调用和结果都能被追踪
- 输出可以回到具体证据
- 新增一个 agent 不需要复制大量旧代码

### 坏信号

- 大部分逻辑都在 system prompt
- 每次出错都要人工读完整对话找原因
- 没法解释为什么这个版本变好或变差
- 一换模型就系统失控

## 12.10 本章结论

原生 Python 开发 agent 的最佳实践，不是追求“写得像框架”，而是追求：

- 抽象边界清楚
- 状态可恢复
- 工具可治理
- 结果可评估
- 产品可演进

只要这几件事做对，你们即使不用成熟框架，也能做出真正可用的 harness agent 系统。
