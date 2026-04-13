# 45. Secrets And Config Management

不要把 secrets 混进 prompt、代码或 artifacts。

## 建议

- 环境变量或密钥管理服务
- 区分 dev/stage/prod
- 不在 trace 中泄露敏感值

## 常见错误

- 把 API key 打进日志
- 把数据库密码放示例配置
