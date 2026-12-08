
import ollama

def send(text, max_tokens=256):

    result = ollama.chat(
        model="qwen3:1.7b",
        messages=[
            {
                "role": "user",
                "content": text
            }
        ],
        keep_alive=-1,
        think=False,
        options={
            "num_predict": max_tokens,
            "temperature": 0
        }
    )

    print("RAW OLLAMA RESPONSE:", result)
    print("MESSAGE CONTENT:", repr(result.message.content))
    print("TOOL CALLS:", result.message.tool_calls)

    return result.message.content.strip()
