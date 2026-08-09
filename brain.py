from ollama import chat

conversation = []


def ask(question):
    conversation.append({
        "role": "user",
        "content": question,
    })

    try:
        response = chat(
            model="llama3.2",
            messages=conversation,
        )
        answer = response["message"]["content"]
    except Exception as exc:
        answer = f"Sorry, I couldn't reach the AI model. ({exc})"

    conversation.append({
        "role": "assistant",
        "content": answer,
    })

    return answer