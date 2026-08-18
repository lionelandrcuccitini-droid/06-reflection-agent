# llm.py
from ollama import Client

client = Client(
    host="http://127.0.0.1:11434",
    trust_env=False
)


def call_llm(messages, tools=None):
    kwargs = {
        "model": "qwen3.5:4b",
        "messages": messages,
    }

    if tools is not None:
        kwargs["tools"] = tools

    return client.chat(**kwargs)