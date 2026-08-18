# researcher.py
import json

from llm import call_llm
from schemas import tools
from tools import available_tools


def researcher_node(state):
    messages = [
        {
            "role": "system",
            "content": (
                "你是研究执行者。"
                "请根据用户目标和研究计划完成任务。"
                "如果需要外部信息或计算，请使用提供的工具。"
                "如果之前 Reviewer 给出了修改建议，"
                "必须根据修改建议改进本次研究结果。"
            ),
        },
        {
            "role": "user",
            "content": (
                f"用户目标：\n"
                f"{state['goal']}\n\n"

                f"研究计划：\n"
                f"{state['plan']}\n\n"

                f"Reviewer 上一次的意见：\n"
                f"{state['review_result']}"
            ),
        },
    ]

    for _ in range(6):
        response = call_llm(
            messages=messages,
            tools=tools,
        )

        messages.append(
            response.message
        )

        if not response.message.tool_calls:
            return {
                "research_result":
                response.message.content
            }

        for tool_call in response.message.tool_calls:
            tool_name = (
                tool_call
                .function
                .name
            )

            tool_args = (
                tool_call
                .function
                .arguments
            )

            print(
                f"\n调用工具：{tool_name}"
            )

            print(
                f"工具参数：{tool_args}"
            )

            if tool_name not in available_tools:
                result = {
                    "error":
                    f"工具不存在：{tool_name}"
                }

            else:
                try:
                    tool_function = (
                        available_tools[
                            tool_name
                        ]
                    )

                    result = tool_function(
                        **tool_args
                    )

                except Exception as error:
                    result = {
                        "error": str(error)
                    }

            print(
                f"工具结果：{result}"
            )

            messages.append(
                {
                    "role": "tool",
                    "tool_name": tool_name,
                    "content": json.dumps(
                        result,
                        ensure_ascii=False,
                    ),
                }
            )

    return {
        "research_result":
        "研究执行次数超过限制"
    }