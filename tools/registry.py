from tools.builtin.get_chapter import GetChapterTool
from tools.builtin.search_passages import SearchPassagesTool

from runtime.tool_dispatcher import ToolRegistry


def build_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(GetChapterTool())
    registry.register(SearchPassagesTool())
    return registry
