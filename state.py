# state.py
from typing import TypedDict


class AgentState(TypedDict):
    goal: str
    plan: str
    research_result: str
    review_result: str
    retry_count: int
    final_answer: str