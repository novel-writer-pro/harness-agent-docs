from __future__ import annotations

from runtime.events import EventEmitter
from runtime.models import AgentSpec, Artifact, ModelAction, Run, RunEvent
from runtime.policy import PolicyEngine
from runtime.tool_dispatcher import ToolDispatcher


class Runner:
    def __init__(
        self,
        event_emitter: EventEmitter,
        tool_dispatcher: ToolDispatcher,
        policy_engine: PolicyEngine,
    ) -> None:
        self.event_emitter = event_emitter
        self.tool_dispatcher = tool_dispatcher
        self.policy_engine = policy_engine

    async def handle_action(self, run: Run, agent: AgentSpec, action: ModelAction) -> Artifact | None:
        if action.type == "state_update" and action.state_delta:
            run.current_state.update(action.state_delta)
            self.event_emitter.emit(
                RunEvent(id="evt_state", run_id=run.id, type="state_updated", payload=action.state_delta)
            )
            return None

        if action.type == "tool_call" and action.tool_name:
            tool = self.tool_dispatcher.registry.get(action.tool_name)
            self.policy_engine.check_tool(agent, tool.spec)
            result = await self.tool_dispatcher.dispatch(action.tool_name, action.arguments or {})
            self.event_emitter.emit(
                RunEvent(
                    id="evt_tool",
                    run_id=run.id,
                    type="tool_call_succeeded",
                    payload={"tool_name": action.tool_name, "summary": result.summary},
                )
            )
            return Artifact(
                id="art_tool",
                run_id=run.id,
                kind="tool_result",
                name=action.tool_name,
                content=result.data or {},
            )

        if action.type == "final":
            return Artifact(
                id="art_final",
                run_id=run.id,
                kind="final_answer",
                name="final_answer",
                content=action.content or {},
            )

        return None
