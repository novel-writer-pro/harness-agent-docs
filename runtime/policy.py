from __future__ import annotations

from runtime.models import AgentSpec, Run, ToolSpec


class PolicyError(RuntimeError):
    pass


class PolicyEngine:
    def check_step_limit(self, run: Run, agent: AgentSpec) -> None:
        if run.step_count > agent.max_steps:
            raise PolicyError("max_steps_exceeded")

    def check_tool(self, agent: AgentSpec, tool: ToolSpec) -> None:
        if agent.tool_names and tool.name not in agent.tool_names:
            raise PolicyError(f"tool_not_allowed:{tool.name}")
