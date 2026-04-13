# API Contracts Compact

## 核心对象

### AgentSpec

- `id`
- `name`
- `version`
- `model`
- `system_prompt`
- `skill_ids`
- `tool_names`
- `max_steps`
- `policies`

### Run

- `id`
- `agent_id`
- `task_type`
- `status`
- `step_count`
- `current_node`
- `current_state`
- `context_summary`
- `input`
- `error`

### Event

- `id`
- `run_id`
- `type`
- `node`
- `payload`
- `usage`
- `created_at`

### Artifact

- `id`
- `run_id`
- `kind`
- `name`
- `node`
- `content`
- `metadata`

## 必要接口

### Run API

- `POST /runs`
- `GET /runs/{run_id}`
- `POST /runs/{run_id}/resume`
- `POST /runs/{run_id}/cancel`
- `GET /runs/{run_id}/events`
- `GET /runs/{run_id}/artifacts`

### Tool API

- `GET /tools`
- `GET /tools/{name}`
- `POST /tools/{name}/dry-run`

### Skill API

- `GET /skills`
- `GET /skills/{skill_id}`
- `POST /skills/{skill_id}/test`

### Eval API

- `POST /evals`
- `GET /evals/{eval_id}`
- `GET /evals/{eval_id}/report`

## 错误码建议

- `invalid_request`
- `agent_not_found`
- `run_not_found`
- `tool_not_found`
- `skill_not_found`
- `validation_failed`
- `policy_denied`
- `approval_required`
- `tool_execution_failed`
- `provider_error`
- `internal_error`

## 设计原则

- 所有关键对象都 schema 化
- 列表接口和详情接口分开
- 不依赖自由文本判断错误
- provider 输出先统一，再进入 runtime
