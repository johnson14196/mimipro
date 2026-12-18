
"""Groq-powered study material generation."""
import os
from openai import OpenAI
from prompts import SYSTEM_PROMPT, TASK_PROMPTS


def generate_material(source_text: str, task: str, model: str | None = None) -> str:
    if task not in TASK_PROMPTS:
        raise ValueError(f"Unknown task: {task}")

    if not source_text.strip():
        raise ValueError("Source text is empty.")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Add it to your .env file."
        )

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    response = client.chat.completions.create(
        model=model or os.getenv(
            "GROQ_MODEL", "llama-3.3-70b-versatile"
        ),
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"Task: {TASK_PROMPTS[task]}\n\n"
                    f"SOURCE TEXT:\n{source_text}"
                ),
            },
        ],
    )

    return response.choices[0].message.content or "No text was returned."
