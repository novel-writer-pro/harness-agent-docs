from __future__ import annotations

from typing import Protocol

from runtime.models import ToolResult, ToolSpec


class Tool(Protocol):
    spec: ToolSpec

    async def execute(self, args: dict) -> dict:
        ...


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.spec.name] = tool

    def get(self, name: str) -> Tool:
        return self._tools[name]


class ToolDispatcher:
    def __init__(self, registry: ToolRegistry) -> None:
        self.registry = registry

    async def dispatch(self, tool_name: str, arguments: dict) -> ToolResult:
        tool = self.registry.get(tool_name)
        data = await tool.execute(arguments)
        return ToolResult(ok=True, data=data, summary={"tool_name": tool_name})
