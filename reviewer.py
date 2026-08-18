# reviewer.py
from llm import call_llm


def reviewer_node(state):
    messages = [
        {
            "role": "system",
            "content": (
                "你是严格的任务质量检查员。"
                "请判断研究结果是否已经充分满足用户目标。"

                "如果结果完整、准确、已经可以回答用户，"
                "只返回：PASS"

                "如果结果不够好，"
                "不要返回 PASS，"
                "直接给出具体修改建议。"
            ),
        },
        {
            "role": "user",
            "content": (
                f"用户目标：\n"
                f"{state['goal']}\n\n"

                f"研究计划：\n"
                f"{state['plan']}\n\n"

                f"研究结果：\n"
                f"{state['research_result']}"
            ),
        },
    ]

    response = call_llm(messages)

    review = (
        response
        .message
        .content
        .strip()
    )

    return {
        "review_result": review,
        "retry_count":
        state["retry_count"] + 1,
    }


def route_after_review(state):
    review = (
        state["review_result"]
        .strip()
        .upper()
    )

    if review == "PASS":
        return "final"

    # 防止模型永远不满意造成死循环
    if state["retry_count"] >= 3:
        return "final"

    return "researcher"