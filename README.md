# Gemini Chain with Fallback

A small Python script that asks Google's Gemini model a question using LangChain. If the call to the primary model fails with an API error, it tries a second model.

## How it works

1. Reads the API key from the `GOOGLE_API_KEY` environment variable and stops if it is missing.
2. Sets up a primary model (`gemini-3.8-flash`) and a fallback model (`gemini-3.5-flash-lite`).
3. Builds a chain: prompt → model → output parser (turns the reply into plain text).
4. Runs the chain and prints the answer. On an API error, runs it again with the fallback model.

The question is written inside `PromptTemplate.from_template(...)` in `gemini_chain.py`. Change it to ask something else.

## Requirements

- Python 3
- A Google Gemini API key (from Google AI Studio)

## How to run (Windows PowerShell)

```powershell
git clone https://github.com/YOUR_USERNAME/gemini-chain.git
cd gemini-chain
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:GOOGLE_API_KEY="your-key-here"
python gemini_chain.py
```

If activation is blocked, run this first, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```
