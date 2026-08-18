# final.py
from llm import call_llm


def final_node(state):
    messages = [
        {
            "role": "system",
            "content": (
                "你是最终回答生成器。"
                "请根据用户目标和最终研究结果，"
                "生成清晰、准确、简洁的用户回答。"

                "不要提到 Planner、Researcher、"
                "Reviewer、State、LangGraph 等内部实现。"
            ),
        },
        {
            "role": "user",
            "content": (
                f"用户目标：\n"
                f"{state['goal']}\n\n"

                f"研究结果：\n"
                f"{state['research_result']}"
            ),
        },
    ]

    response = call_llm(messages)

    return {
        "final_answer":
        response.message.content
    }