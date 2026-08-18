# graph.py
from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from state import AgentState
from planner import planner_node
from researcher import researcher_node
from reviewer import (
    reviewer_node,
    route_after_review,
)
from final import final_node


builder = StateGraph(
    AgentState
)


builder.add_node(
    "planner",
    planner_node,
)

builder.add_node(
    "researcher",
    researcher_node,
)

builder.add_node(
    "reviewer",
    reviewer_node,
)

builder.add_node(
    "final",
    final_node,
)


builder.add_edge(
    START,
    "planner",
)

builder.add_edge(
    "planner",
    "researcher",
)

builder.add_edge(
    "researcher",
    "reviewer",
)


builder.add_conditional_edges(
    "reviewer",
    route_after_review,
    {
        "researcher": "researcher",
        "final": "final",
    },
)


builder.add_edge(
    "final",
    END,
)


graph = builder.compile()