from __future__ import annotations

from runtime.models import ToolSpec
from tools.base import BaseTool


class GetChapterTool(BaseTool):
    spec = ToolSpec(
        name="get_chapter",
        description="Return a chapter record by id.",
        input_schema={
            "type": "object",
            "properties": {
                "book_id": {"type": "string"},
                "chapter_id": {"type": "integer"},
            },
            "required": ["book_id", "chapter_id"],
        },
        output_schema={
            "type": "object",
            "properties": {
                "chapter_id": {"type": "integer"},
                "title": {"type": "string"},
                "text": {"type": "string"},
            },
            "required": ["chapter_id", "title", "text"],
        },
    )

    async def execute(self, args: dict) -> dict:
        return {
            "chapter_id": args["chapter_id"],
            "title": "Example Chapter",
            "text": "This is a placeholder chapter body.",
        }
