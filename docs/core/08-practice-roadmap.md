# 08. Practice Roadmap

这一章给出一个实际可执行的学习与落地顺序。

## 8.1 第一阶段：建立最小认知闭环

目标：

- 理解 agent 不是单纯聊天
- 能写最小 tool calling demo
- 能做最小 RAG

实践步骤：

1. 用一个模型 API 跑通结构化输出
2. 跑通一个最小 tool call
3. 做一个最小文档检索问答
4. 给输出加 citation

完成标准：

- 你能清楚说明 prompt、tool、retrieval 分别在解决什么

## 8.2 第二阶段：建立 workflow 闭环

目标：

- 让任务不再是单轮

实践步骤：

1. 设计任务状态机
2. 把一个任务拆成 3 到 5 个阶段
3. 让每个阶段输出 artifact
4. 支持失败重试和 resume

完成标准：

- 中断后能恢复，不必从头再跑

## 8.3 第三阶段：建立 skill 闭环

目标：

- 让不同任务方法可复用

实践步骤：

1. 设计 skill spec
2. 把 3 个 skill 版本化
3. 给 skill 增加输入输出 schema
4. 给 skill 加评估样例

完成标准：

- 同一 skill 改版后能做回归比较

## 8.4 第四阶段：建立 eval 闭环

目标：

- 不再靠感觉判断 agent 变好没有

实践步骤：

1. 建一组固定测试集
2. 定义 3 到 5 个关键指标
3. 每次改 prompt / skill / tool schema 后跑回归
4. 记录结果趋势

完成标准：

- 你能用数据解释为什么某个版本更好

## 8.5 第五阶段：建立平台闭环

目标：

- 从“做一个 agent”过渡到“做 agent 开发工具”

实践步骤：

1. 抽离 agent spec
2. 抽离 skillkit
3. 抽离 tool registry
4. 抽离 trace / replay
5. 抽离 eval harness

完成标准：

- 新做一个 agent 不需要复制粘贴旧项目

## 8.6 推荐的实现顺序

### 路线 1：Python 路线

适合：

- 想快速试验
- 文档和知识场景重
- 要接大量 AI 生态组件

推荐顺序：

1. Python + FastAPI
2. 向量库
3. 简单 workflow runtime
4. skill registry
5. eval runner

### 路线 2：Go 路线

适合：

- 团队服务端工程能力强
- 更看重工程约束和性能

推荐顺序：

1. Go + HTTP API
2. Eino 或自建轻量组件抽象
3. 工作流与事件系统
4. 知识层与缓存
5. 平台化抽象

## 8.7 建议的每周节奏

### 第 1 周

- 学 agent 基本抽象
- 跑最小 tool use
- 跑最小 RAG

### 第 2 周

- 做小说 ingestion
- 做章节切分和摘要

### 第 3 周

- 做人物和事件抽取
- 建立简单知识存储

### 第 4 周

- 做角色成长线分析
- 引入 citation 输出

### 第 5 周

- 做 trace 和 eval
- 补 resume 和 artifact store

### 第 6 周

- 抽离 skillkit 和 tool registry
- 把产品形态升级成开发平台雏形

## 8.8 一些非常务实的开发建议

- 所有输出都尽量结构化
- 所有重要中间结果都持久化
- 所有工具调用都记录事件
- 所有高风险行为都放到 policy 控制
- 所有重要能力都做最小 eval
- 不要一开始就做通用多 agent 平台
- 不要把主要逻辑写进 prompt

## 8.9 一套最小文件结构建议

```text
docs/
agents/
skills/
tools/
evals/
runtime/
apps/
  novel_agent/
```

建议职责：

- `agents/` 放 agent spec
- `skills/` 放 skill 定义
- `tools/` 放 tool adapters
- `evals/` 放测试集与评估脚本
- `runtime/` 放状态机和事件系统
- `apps/` 放具体产品

## 8.10 本章结论

最重要的不是“学了多少框架”，而是建立 5 个闭环：

- API 闭环
- workflow 闭环
- skill 闭环
- eval 闭环
- platform 闭环

有了这 5 个闭环，你才能持续把一个 demo 演化成产品，把一个产品演化成平台。
