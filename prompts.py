"""Reusable prompts for source-grounded study materials."""

SYSTEM_PROMPT = """You are a careful study assistant. Use only the supplied source text.
Do not invent facts, definitions, examples, page numbers, or citations.
If the source does not contain enough information, say so clearly.
Keep technical terms accurate and explain them in student-friendly language."""

TASK_PROMPTS = {
    "Study notes": "Create organized study notes with headings, concise explanations, key terms, and a final recap.",
    "Short summary": "Write a concise summary of the main ideas in the supplied source text.",
    "Important questions": "Create 8 useful revision questions with brief answers based only on the supplied source text.",
    "Flashcards": "Create 10 question-and-answer flashcards. Keep each answer short and source-grounded.",
}
