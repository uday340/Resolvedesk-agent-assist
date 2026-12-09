# ResolveDesk – AI Agent Assist

A Streamlit customer-support copilot prototype with Groq-powered transcript understanding, local policy retrieval, compliance warning heuristics, and post-call review.

## Features
- Speaker-labelled customer/agent transcript turns
- Groq AI analysis for intent, sentiment, emotion cues, issue summary and suggested wording
- Local JSON policy library supplies the SOP steps; the model is not allowed to invent policies
- Deterministic compliance checks as a second safety layer
- Safe local-rule fallback when the API key is missing, the provider is unavailable, or the request fails
- Post-call summary, disposition suggestion, QA checklist and CSV/TXT exports

## Requirements
- Python 3.10 or newer
- A Groq API key (free-tier availability and limits depend on your Groq account)

## Windows / VS Code setup
1. Extract this ZIP.
2. Open the `resolvedesk_agent_assist` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the same terminal and retry activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

6. Create a file named `.env` in the project root (same folder as `app.py`) and add:

```env
GROQ_API_KEY=your_actual_groq_key_here
GROQ_MODEL=openai/gpt-oss-20b
```

Replace the placeholder with your own key. Never share it, paste it into chat, or commit `.env` to GitHub. The `.gitignore` file already excludes it.

7. Test the API connection:

```powershell
python check_groq.py
```

8. Start the app:

```powershell
python -m streamlit run app.py
```

Open the local URL printed in the terminal (usually `http://localhost:8501`). If that port is busy, Streamlit may use another port such as 8502.

## If you already have a virtual environment
Activate it, then run `python -m pip install -r requirements.txt`. If activation is troublesome, use the venv executable directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Demo test messages
- Delivery: `My order has not arrived yet. I have been waiting for five days.`
- Billing: `I am very frustrated because my electricity bill is too high.`
- Duplicate payment: `I was charged twice for the same order.`
- Compliance: `I need my payment status.` followed by an agent message such as `I guarantee you will get a refund today.`

## Testing
Run the local unit tests with:

```powershell
python -m pytest -q
```

## Architecture and safety
Transcript → Groq LLM interpretation → local JSON policy lookup → deterministic compliance checks → agent guidance and suggested wording → call review. If AI fails, the app falls back to local rules. Unknown policy cases should be clarified or escalated; no policy is invented.

This is a transcript-driven prototype. It does not capture microphone audio, connect to a phone system, or provide automatic speech-to-text. Emotion detection and compliance alerts are decision-support signals, not definitive assessments or legal compliance certification. Policy JSON entries are illustrative and must be replaced with approved organisational SOPs before production use. Use synthetic demo data; do not enter passwords, OTPs, payment credentials, or sensitive personal data.
