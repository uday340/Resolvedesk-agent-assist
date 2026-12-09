
"""Check whether the configured Groq API key can call the selected model."""

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

key = os.getenv("GROQ_API_KEY", "").strip()

if not key:
    raise SystemExit(
        "GROQ_API_KEY is missing. Add it to the .env file first."
    )

model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

try:
    client = Groq(
        api_key=key,
        timeout=30.0,
        max_retries=0
    )

    result = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "Reply with exactly: ResolveDesk AI connection successful."
            },
            {
                "role": "user",
                "content": "Connection test"
            },
        ],
        temperature=0,
        max_completion_tokens=100,
    )

    message = result.choices[0].message.content

    if message:
        print(message)
    else:
        print("Groq connected, but the model returned an empty response.")

    print("Model tested:", model)
    print("Finish reason:", result.choices[0].finish_reason)

except Exception as error:
    print("Groq connection failed.")
    print("Error:", error)
