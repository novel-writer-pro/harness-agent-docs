# 36. Queues, Workers And Scheduling

长任务不要全塞 HTTP 请求线程里。

## 建议

- API 负责创建 run
- worker 负责执行 run
- queue 负责任务调度

## 适合排队的任务

- 批量摘要
- 全书分析
- 评估任务
