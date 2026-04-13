from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


RunStatus = Literal[
    "created",
    "running",
    "waiting_for_tool",
    "waiting_for_approval",
    "paused",
    "resuming",
    "completed",
    "failed",
    "cancelled",
]


class AgentSpec(BaseModel):
    id: str
    name: str
    version: str
    model: str
    system_prompt: str
    skill_ids: list[str] = Field(default_factory=list)
    tool_names: list[str] = Field(default_factory=list)
    max_steps: int = 20
    policies: dict[str, Any] = Field(default_factory=dict)


class Run(BaseModel):
    id: str
    agent_id: str
    task_type: str
    status: RunStatus
    step_count: int = 0
    input: dict[str, Any]
    current_node: str | None = None
    current_state: dict[str, Any] = Field(default_factory=dict)
    context_summary: str | None = None
    error: dict[str, Any] | None = None


class RunEvent(BaseModel):
    id: str
    run_id: str
    type: str
    node: str | None = None
    payload: dict[str, Any] = Field(default_factory=dict)


class Artifact(BaseModel):
    id: str
    run_id: str
    kind: str
    name: str
    node: str | None = None
    content: dict[str, Any] | str
    metadata: dict[str, Any] = Field(default_factory=dict)


class ToolSpec(BaseModel):
    name: str
    description: str
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    safety_mode: str = "read_only"
    approval_required: bool = False


class ToolResult(BaseModel):
    ok: bool
    data: dict[str, Any] | None = None
    error: dict[str, Any] | None = None
    summary: dict[str, Any] = Field(default_factory=dict)


class ModelAction(BaseModel):
    type: Literal["final", "tool_call", "state_update", "select_skill", "request_approval"]
    content: dict[str, Any] | str | None = None
    tool_name: str | None = None
    arguments: dict[str, Any] | None = None
    skill_id: str | None = None
    state_delta: dict[str, Any] | None = None
