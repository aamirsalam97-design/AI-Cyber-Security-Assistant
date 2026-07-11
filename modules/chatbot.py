import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise Exception("GROQ_API_KEY not found in .env file")

client = Groq(api_key=API_KEY)


def ask_ai(question):
    print("Using Groq chatbot")
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a Cyber Security Expert. "
                        "Answer ONLY cyber security related questions. "
                        "If the question is not related to cyber security, reply: "
                        "'I only answer Cyber Security related questions.'"
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.5,
            max_completion_tokens=500,
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"