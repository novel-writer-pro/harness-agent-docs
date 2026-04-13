# 51. Deployment Architecture

最小部署架构通常包含：

- API service
- worker service
- database
- cache/queue
- object storage

## 演进路径

- 单机
- 分离 API 和 worker
- 多 worker 水平扩展
