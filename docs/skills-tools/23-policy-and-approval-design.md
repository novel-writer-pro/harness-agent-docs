# 23. Policy And Approval Design

policy 决定 agent 能做什么，approval 决定哪些动作必须人工接管。

## policy 应控制

- 允许 tools
- 最大步数
- 最大成本
- 最大运行时间
- 网络权限
- 文件系统权限

## approval 适合的场景

- 外部写入
- 删除
- 发布
- 高金额调用
- 敏感数据导出

## 最佳实践

- policy 配置化
- approval 事件化
- 审批结果可回放
