# 38. Artifact Storage And Versioning

artifact 是系统资产，不是临时产物。

## 需要版本化的 artifact

- summaries
- extracted entities
- reports
- graph snapshots

## 存储建议

- metadata 入数据库
- 大内容入对象存储或文件存储
- 版本号和来源必存
