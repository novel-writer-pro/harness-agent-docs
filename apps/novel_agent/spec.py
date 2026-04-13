from runtime.models import AgentSpec


NOVEL_AGENT = AgentSpec(
    id="novel-agent-v1",
    name="Novel Agent",
    version="0.1.0",
    model="gpt-4.1",
    system_prompt="You are a grounded novel analysis agent. Always prefer evidence and citations.",
    skill_ids=["chapter_summary", "character_arc"],
    tool_names=["get_chapter", "search_passages"],
)
