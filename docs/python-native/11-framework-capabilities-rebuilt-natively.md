# 11. Framework Capabilities Rebuilt Natively

这一章的目标不是教你怎么用某个框架，而是帮你看透：

`这些框架到底帮你做了什么，以及你怎样用原生 Python 把核心能力自己复刻出来。`

## 11.1 LangChain 主要帮你做了什么

最核心的不是“神奇智能”，而是下面这些通用能力：

- prompt 模板管理
- model 调用封装
- tool 包装
- chain 组合
- output parser
- callback / tracing

### 你可以怎样原生复刻

#### Prompt Template

自己写一个安全的模板层：

```python
from string import Template


def render_template(text: str, data: dict[str, str]) -> str:
    return Template(text).safe_substitute(**data)
```

#### Output Parser

用 Pydantic 强校验：

```python
class CharacterSummary(BaseModel):
    name: str
    traits: list[str]
    key_events: list[str]
```

#### Chain

不要先做大而全 chain，把它理解成函数组合：

```python
async def summarize_chapter(text: str) -> dict:
    ...


async def extract_characters(summary: dict) -> dict:
    ...


async def build_report(chapter_result: dict) -> dict:
    ...
```

### 原理

LangChain 的价值是把这些步骤标准化，但本质不是必须靠框架才能实现。

## 11.2 LangGraph 主要帮你做了什么

LangGraph 最核心的能力是：

- 状态图
- 节点执行
- 条件跳转
- durable execution
- human-in-the-loop

### 原生复刻的最小方法

你可以直接把 workflow 建模成状态机。

```python
class WorkflowNode(BaseModel):
    name: str
    next_nodes: list[str]


class WorkflowState(BaseModel):
    current_node: str
    payload: dict
```

再实现一个节点调度器：

```python
class WorkflowRunner:
    def __init__(self, nodes: dict[str, callable]):
        self.nodes = nodes

    async def run(self, state: WorkflowState) -> WorkflowState:
        while state.current_node != "END":
            handler = self.nodes[state.current_node]
            state = await handler(state)
        return state
```

### 小说分析的节点示例

- `INGEST`
- `SPLIT_CHAPTERS`
- `EXTRACT_ENTITIES`
- `BUILD_TIMELINE`
- `ANALYZE_ARC`
- `WRITE_REPORT`
- `END`

### 关键原理

LangGraph 不是“会推理的图”，它本质上是：

- 图式 workflow
- 状态持久化
- 节点函数调度

如果你理解这一点，就能自己写最小版本。

## 11.3 LlamaIndex 主要帮你做了什么

它最核心做的是：

- 文档加载
- chunking
- indexing
- retrieval
- response synthesis
- 文档代理

### 原生复刻思路

#### Document Loader

自己定义文档对象：

```python
class Document(BaseModel):
    id: str
    text: str
    metadata: dict
```

#### Chunking

自己写分块逻辑：

```python
def split_text(text: str, chunk_size: int = 800, overlap: int = 100) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks
```

#### Index

自己维护：

- chunk metadata
- embedding vectors
- chapter / scene / book_id filters

#### Retrieval

原理上就是：

- embed query
- ANN 搜索
- metadata 过滤
- rerank

#### Response Synthesis

把 retrieval hits 作为 evidence 交给分析 skill。

### 关键原理

LlamaIndex 的重要价值是“知识组织层”，不是 agent orchestration 本身。

## 11.4 Eino 主要帮你做了什么

Eino 更值得学习的是工程设计思想，而不是简单模仿 API。

它的一些关键思路包括：

- 组件化节点
- 图编排
- Go 风格强类型约束
- 面向工程稳定性
- 对 agent 运行过程更强调控制而非自由拼接

### 你能借鉴什么到 Python 原生开发里

#### 1. 强类型边界

不要全用 `dict[str, Any]`。

对关键对象定义明确模型：

- run input
- node output
- tool output
- skill result

#### 2. 图优先，而不是 prompt 优先

先定义节点和边，再考虑每个节点里怎么调模型。

#### 3. 组合优先，而不是继承优先

节点之间尽量组合，不要搞庞大的基类体系。

#### 4. 显式错误传递

错误应有统一结构：

```python
class RuntimeErrorInfo(BaseModel):
    code: str
    message: str
    retryable: bool = False
    details: dict = Field(default_factory=dict)
```

### 一个很实用的衔接技巧

如果你以后要和 Eino 对接：

- 在 Python 里把 `spec / event / artifact / state` 模型先定义稳定
- 让跨语言的通信只走稳定 JSON schema

这样以后迁移到 Go 或与 Go 服务协作更容易。

## 11.5 自己复刻“框架能力”时最容易写歪的地方

### 错误 1：先模仿完整 API 表面

不重要。

先抓核心：

- 状态
- 节点
- 工具
- 事件
- 恢复

### 错误 2：把所有功能都做成 decorator 魔法

看起来优雅，后期很难调试。

### 错误 3：没有统一 trace 模型

没有 trace，就没有平台化。

### 错误 4：retrieval 和 analysis 混在一起

知识层应该可替换，分析层应该可复用。

## 11.6 一个建议的“最小复刻路线”

### 第 1 步：复刻 LangChain 的最小价值

- 模板
- model client
- output parser
- tool wrapper

### 第 2 步：复刻 LangGraph 的最小价值

- 状态机
- 节点
- 条件跳转
- resume

### 第 3 步：复刻 LlamaIndex 的最小价值

- 文档对象
- chunk
- index
- retrieval
- citation

### 第 4 步：吸收 Eino 的工程思想

- 强类型
- 显式图
- 组件边界
- 工程稳态

## 11.7 本章结论

真正成熟的团队，不是“深度绑定某个框架”，而是：

- 能看透框架提供的抽象价值
- 能复刻最重要的 20% 能力
- 在自己的平台里掌控核心 runtime

框架应该帮助你更快理解原理，而不是替代你建立系统能力。
