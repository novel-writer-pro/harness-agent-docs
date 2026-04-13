# 19. Runtime Patterns And Anti-Patterns

## 推荐模式

- 状态机驱动
- event first
- artifact 持久化
- tool 和 workflow 解耦
- policy 独立
- resume 依赖 state，不依赖长对话

## 反模式

- 所有状态都在 messages 里
- runner 直接调用数据库和 tool 细节
- prompt 同时承担策略、流程、格式、业务逻辑
- 无 trace
- 用自由文本当中间产物
