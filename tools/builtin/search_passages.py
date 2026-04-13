from __future__ import annotations

from runtime.models import ToolSpec
from tools.base import BaseTool


class SearchPassagesTool(BaseTool):
    spec = ToolSpec(
        name="search_passages",
        description="Search passages by semantic query.",
        input_schema={
            "type": "object",
            "properties": {
                "book_id": {"type": "string"},
                "query": {"type": "string"},
                "top_k": {"type": "integer"},
            },
            "required": ["book_id", "query"],
        },
        output_schema={
            "type": "object",
            "properties": {"hits": {"type": "array"}},
            "required": ["hits"],
        },
    )

    async def execute(self, args: dict) -> dict:
        return {
            "hits": [
                {
                    "chapter_id": 1,
                    "scene_id": "scene_001",
                    "excerpt": "placeholder passage",
                    "score": 0.99,
                }
            ]
        }
