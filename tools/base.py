from __future__ import annotations

from runtime.models import ToolSpec


class BaseTool:
    spec: ToolSpec

    async def execute(self, args: dict) -> dict:
        raise NotImplementedError
