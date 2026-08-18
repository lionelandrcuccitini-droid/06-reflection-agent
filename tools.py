# tools.py
def get_weather(city: str):
    data = {
        "深圳": {
            "weather": "晴",
            "temperature": 30
        },
        "北京": {
            "weather": "多云",
            "temperature": 25
        }
    }

    return data.get(
        city,
        {"error": f"没有找到城市：{city}"}
    )


def calculate(a: float, b: float, operation: str):
    if operation == "add":
        return {"result": a + b}

    if operation == "subtract":
        return {"result": a - b}

    if operation == "multiply":
        return {"result": a * b}

    if operation == "divide":
        if b == 0:
            return {"error": "除数不能为0"}
        return {"result": a / b}

    return {"error": "不支持的运算"}


available_tools = {
    "get_weather": get_weather,
    "calculate": calculate
}