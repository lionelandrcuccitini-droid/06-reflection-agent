# planner.py
from llm import call_llm


def planner_node(state):
    messages = [
        {
            "role": "system",
            "content": (
                "你是任务规划器。"
                "请根据用户目标生成简洁、可执行的研究计划。"
            )
        },
        {
            "role": "user",
            "content": state["goal"]
        }
    ]

    response = call_llm(messages)

    return {
        "plan": response.message.content
    }