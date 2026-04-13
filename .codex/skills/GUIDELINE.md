# Skills Guideline

这份文件用于后续继续开发 skill / prompt / tool / runtime 时直接复用。

## 1. 总原则

- skill 是任务方法论模块，不是大 prompt 文件
- tool 是动作接口，不是业务逻辑容器
- runtime 是任务执行系统，不是聊天壳
- retrieval 负责找证据，不负责替 skill 做结论
- eval 负责定义质量，不负责直接决定实现

## 2. 写 skill 的规则

每个 skill 至少应包含：

- `id`
- `version`
- `description`
- `task_types`
- `input_schema`
- `output_schema`
- `recommended_tools`

### skill 设计要求

- 单一职责
- 输入输出结构化
- 推荐 tools 显式声明
- 有失败行为定义
- 有至少 3 个测试样例

### 什么时候不该新建 skill

- 只是格式变化
- 只是一个 tool 包装
- 只是 prompt 文字微调

## 3. 写 prompt 的规则

- 只放稳定规则和方法论
- 不放复杂流程分支
- 不放权限逻辑
- 不放数据库状态
- 明确 citation 和 abstain 规则

### prompt 最容易出错的地方

- 试图让 prompt 解决 retrieval 缺陷
- 试图让 prompt 承担 workflow
- 试图让 prompt 记住一切状态

## 4. 写 tool 的规则

每个 tool 必须：

- 有稳定名字
- 有输入 schema
- 有输出 schema
- 标明安全级别
- 返回结构化结果

### tool 不该做什么

- 不该隐式修改全局状态
- 不该偷偷访问未声明资源
- 不该返回只有自然语言的大段文本

## 5. 写 runtime 逻辑的规则

- 所有状态变更都尽量事件化
- 所有重要中间结果都 artifact 化
- provider 输出先转成统一 `ModelAction`
- 恢复优先依赖 `state + artifacts`

## 6. 小说场景的额外要求

### skill 必须优先考虑

- chapter / scene 粒度
- alias resolution
- timeline
- citations

### 输出必须尽量包含

- 结论
- 证据
- 章节/场景定位
- 置信度或不确定说明

## 7. 评审时怎么判断 skill 写得好不好

- schema 是否清楚
- 任务边界是否清楚
- 是否能独立评估
- 是否依赖过长 prompt
- 是否要求了 citations

## 8. 最务实的一句判断

如果一个 skill 改了之后：

- 无法单独测试
- 无法说明影响范围
- 无法明确输出契约

那这个 skill 设计就是不合格的。
