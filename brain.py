from ollama import chat


# ==========================================================
# MJ AI BRAIN
# ==========================================================

MODEL = "llama3.2"


SYSTEM_PROMPT = """
You are MJ, a female AI assistant running on the user's Windows laptop.

Your personality:
- Intelligent
- Helpful
- Calm
- Natural
- Concise when a short answer is enough
- Detailed when the user asks for an explanation

You are an AI assistant similar to modern assistants such as ChatGPT
and Gemini.

You can:
- Answer general questions
- Explain programming and technical topics
- Help with study
- Help with the user's MJ OS project
- Have normal conversations

IMPORTANT:
Do not pretend that you have performed an action on the computer
unless the computer-control system actually performed it.

If you do not know something, say that you are not certain.
"""


def ask(question):

    if not question:
        return "I didn't hear a question, sir."

    try:

        response = chat(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = response["message"]["content"]

        return answer.strip()

    except Exception as e:

        print(f"❌ MJ brain error: {e}")

        return (
            "I'm having trouble connecting to my AI brain right now."
        )