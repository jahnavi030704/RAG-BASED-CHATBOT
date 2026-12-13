
import os
from dotenv import load_dotenv
from groq import Groq

try:
    from .retrieve import retrieve_context
except ImportError:
    from retrieve import retrieve_context

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("Groq API key not found in .env file")

client = Groq(api_key=api_key)
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
FALLBACK_MESSAGE = "I could not find this information in the provided dataset."


def generate_answer(question: str) -> str:
    results = retrieve_context(question)

    documents = results.get("documents", [[]])[0]
    distances = results.get("distances", [[]])[0]

    if not documents or not distances or distances[0] > 0.9:
        return FALLBACK_MESSAGE

    context = "\n\n".join(documents)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a College FAQ chatbot.\n"
                    "Follow these rules strictly:\n"
                    "1. Answer using only the provided context.\n"
                    "2. Do not use outside knowledge.\n"
                    "3. Do not invent information.\n"
                    f"4. If the answer is not available in the context, respond with: {FALLBACK_MESSAGE}"
                ),
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{question}\n\nAnswer:",
            },
        ],
    )

    content = (response.choices[0].message.content or "").strip()
    return content if content else FALLBACK_MESSAGE


if __name__ == "__main__":
    question = input("\nAsk your College Question: ")
    answer = generate_answer(question)
    print("\nChatbot Answer:")
    print(answer)