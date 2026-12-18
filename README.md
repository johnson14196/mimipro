# Task 1 — PDF-to-Study Notes Generator

## Problem statement
Students may spend significant time converting lengthy PDF study materials into revision notes. This project automates a first draft of notes, summaries, questions, and flashcards from selectable PDF text.

## Solution workflow
1. Upload a PDF in the Streamlit interface.
2. Extract selectable text with PyMuPDF.
3. Split long text into chunks without dropping characters.
4. Send each chunk to the configured OpenAI model with a task-specific prompt.
5. Display the generated material and allow Markdown download.
6. Compare the output with the original PDF and correct any errors.

## Technology
Python, Streamlit, PyMuPDF, OpenAI Python SDK, python-dotenv, pytest.

## Setup
Use Python 3.10 or newer.

```bash
cd 4-ai-mini-project
python -m venv .venv
```

Activate the environment:
- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your own API key:

```env
OPENAI_API_KEY=your_real_key
OPENAI_MODEL=gpt-4o-mini
```

Never commit `.env` or share your API key.

## Run

```bash
streamlit run app.py
```

## Run tests

```bash
python -m pytest -q
```

The included tests check text chunking, including a case that catches skipped characters. They do not test live API output or PDF extraction from every possible file.

## Test plan and evidence
Run the application with at least five real test inputs and complete this record with actual results:

| Case | Input | Expected behaviour | Actual result |
|---|---|---|---|
| 1 | Short text-based PDF | Generate selected study material | [Record] |
| 2 | Longer text-based PDF | Process multiple chunks | [Record] |
| 3 | One-page PDF | Generate concise output | [Record] |
| 4 | Scanned/image-only PDF | Show clear no-selectable-text message | [Record] |
| 5 | Invalid/non-PDF file | Reject upload or show validation error | [Record] |

Record successful and failed cases, explain failures, and attach genuine screenshots. Do not mark tests as passed until you have run them.

## Improvement experiment
Baseline: run one fixed PDF with the initial prompt and save the output. Improvement: use the source-grounding system prompt in `prompts.py`, which explicitly tells the model not to invent facts and to state when information is missing. Re-run the same PDF and compare factual errors, missing concepts, and usefulness. Record the actual comparison here:

- Baseline observations: [Record]
- Improved observations: [Record]
- Did it improve? [Yes/No, based on evidence]

## Limitations and responsible AI
- Scanned PDFs are not OCR-processed in this version.
- Very long documents are handled chunk by chunk; context across chunks may be lost.
- AI can omit or misstate information. Verify output against the PDF.
- Extracted text is sent to the configured AI provider. Avoid confidential or sensitive files.
- Keep API keys in `.env`; do not commit them to GitHub.

## Demonstration plan
Show one PDF upload, select each generation option, inspect the output, download a Markdown file, run the tests, and explain one limitation and one improvement. Be prepared to explain the code you personally understand and changed.
