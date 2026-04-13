# Agent Review Rubric

这份文件用于评审一个新的 agent 设计、skill 设计或 runtime 改动。

## 一、任务定义

### 检查点

- 任务目标是否明确
- 不做什么是否明确
- 完成标准是否明确

### 差的表现

- “什么都能做”
- 没有可验证结果

## 二、输入输出契约

### 检查点

- 输入 schema 是否明确
- 输出 schema 是否明确
- 是否要求 citations

### 差的表现

- 只写 prompt，不写 schema
- 输出是任意长自然语言

## 三、tool 与 skill 边界

### 检查点

- tool 是否窄而稳
- skill 是否单一职责
- tool 和 skill 是否职责分离

### 差的表现

- skill 内偷偷做大量 tool 逻辑
- tool 自己做复杂业务判断

## 四、workflow 与状态

### 检查点

- 是否有显式 workflow
- 是否有 `current_node`
- 是否有 `current_state`
- 是否支持 resume

### 差的表现

- 完全靠消息历史恢复
- 没有节点概念

## 五、retrieval 与知识层

### 检查点

- 是否有适合场景的 retrieval 设计
- 是否做了 metadata 过滤
- 是否考虑了 summary layer 或 graph

### 差的表现

- 只靠一个向量索引解决所有问题

## 六、policy 与 approval

### 检查点

- 是否定义 tool allowlist
- 是否定义高风险动作审批
- 是否有 max steps / max cost

### 差的表现

- 只靠 prompt 提醒安全

## 七、eval 与发布

### 检查点

- 是否有最小 eval 集
- 是否有 golden cases
- 是否有失败分类

### 差的表现

- 只靠 demo 判断“效果不错”

## 八、可维护性

### 检查点

- ownership 是否清楚
- 变更影响范围是否可判断
- 是否容易扩展新场景

### 差的表现

- 改动一处会牵动全系统
- 无法说明谁负责什么

## 一个总评分思路

可以按下面 5 档粗略判断：

- `A`
  任务清晰，结构稳定，可评估，可恢复，可扩展
- `B`
  核心结构合理，但个别层还不稳定
- `C`
  能做 demo，但产品化明显不足
- `D`
  高度依赖 prompt，系统边界不清
- `F`
  基本不可维护或不可评估
