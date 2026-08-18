# main.py
from graph import graph


while True:
    goal = input(
        "\n你："
    ).strip()

    if goal.lower() in [
        "exit",
        "quit",
    ]:
        print(
            "程序已退出"
        )
        break

    initial_state = {
        "goal": goal,
        "plan": "",
        "research_result": "",
        "review_result": "",
        "retry_count": 0,
        "final_answer": "",
    }

    result = graph.invoke(
        initial_state
    )

    print(
        "\nAI："
    )

    print(
        result["final_answer"]
    )

    print(
        "\n最终 State："
    )

    print(
        result
    )