
"""Groq-powered AI analysis for ResolveDesk."""

import json
import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

DEFAULT_MODEL = "openai/gpt-oss-20b"

ALLOWED_SENTIMENTS = {
    "Positive",
    "Neutral",
    "Concerned",
    "Frustrated"
}

ALLOWED_DISPOSITIONS = {
    "GUIDANCE",
    "FOLLOW_UP_REQUIRED",
    "NEEDS_CLARIFICATION"
}


def get_setting(name, default=""):
    """Read configuration from environment or Streamlit Cloud secrets."""

    value = os.getenv(name, "").strip()

    if value:
        return value

    try:
        value = str(st.secrets.get(name, default)).strip()
        return value
    except Exception:
        return str(default).strip()


MODEL = get_setting("GROQ_MODEL", DEFAULT_MODEL)


def analyze_conversation(transcript, policies=None):
    """Analyse a customer conversation using Groq AI."""

    api_key = get_setting("GROQ_API_KEY")

    if not api_key:
        print("Groq unavailable: GROQ_API_KEY is missing.")
        return None

    if not transcript:
        print("Groq unavailable: transcript is empty.")
        return None

    recent_turns = transcript[-16:]
    conversation_lines = []

    for turn in recent_turns:
        if not isinstance(turn, dict):
            continue

        speaker = str(turn.get("speaker", "Unknown"))
        message = str(turn.get("text", "")).strip()

        if message:
            conversation_lines.append(
                f"{speaker}: {message}"
            )

    conversation = "\n".join(conversation_lines)

    if not conversation:
        print("Groq unavailable: no valid conversation text.")
        return None

    # Prepare the approved local policy records.
    policy_records = []
    valid_policy_ids = set()

    for policy in policies or []:
        if not isinstance(policy, dict):
            continue

        policy_id = str(policy.get("id", "")).strip()

        if not policy_id:
            continue

        valid_policy_ids.add(policy_id)

        policy_records.append({
            "id": policy_id,
            "title": policy.get("title", ""),
            "intent": policy.get("intent", ""),
            "keywords": policy.get("keywords", []),
            "steps": policy.get("steps", []),
            "suggested_phrase": policy.get(
                "suggested_phrase", ""
            )
        })

    policy_context = json.dumps(
        policy_records,
        ensure_ascii=False
    )

    system_prompt = f"""
You are ResolveDesk, an AI customer-support copilot.

Analyse the speaker-labelled conversation.
Focus especially on the latest customer message.

Understand informal language, spelling mistakes,
synonyms and the full conversation context.

Return ONLY a valid JSON object in this format:

{{
    "intent": "short issue category",
    "sentiment": "Positive, Neutral, Concerned, or Frustrated",
    "emotion_cues": ["observable emotion cue"],
    "customer_issue": "one sentence describing the issue",
    "policy_id": "valid policy ID or null",
    "policy_reason": "reason for policy selection",
    "agent_guidance": "recommended next action",
    "suggested_response": "empathetic customer response",
    "summary": "short conversation summary",
    "disposition": "GUIDANCE, FOLLOW_UP_REQUIRED, or NEEDS_CLARIFICATION"
}}

APPROVED LOCAL POLICIES:
{policy_context}

IMPORTANT RULES:

1. Select policy IDs only from the supplied local policies.
2. Match policies by meaning, not just exact keywords.
3. Return null if no policy is relevant.
4. Never invent company procedures or policy steps.
5. Use the approved local policy as the source of truth.
6. Never invent delivery dates, payment status or refund eligibility.
7. Never promise an unverified outcome.
8. Never request passwords, PINs or OTPs.
9. Never claim verification is complete without confirmation.
10. Ask for clarification if the issue is unclear.
11. Keep responses concise, professional and empathetic.
12. Do not treat an agent's statement as verified evidence.
13. Suggested responses must not claim that an action was
    completed unless the conversation confirms it.
"""

    try:
        client = Groq(
            api_key=api_key,
            timeout=30.0,
            max_retries=1
        )

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": conversation
                }
            ],
            temperature=0.2,
            max_completion_tokens=1500,
            response_format={
                "type": "json_object"
            }
        )

        if not response.choices:
            print("Groq returned no response choices.")
            return None

        raw = response.choices[0].message.content

        if not raw or not raw.strip():
            print("Groq returned an empty response.")
            return None

        result = json.loads(raw)

        if not isinstance(result, dict):
            print("Groq response was not a JSON object.")
            return None

        # Validate sentiment.
        sentiment = str(
            result.get("sentiment", "Neutral")
        ).title()

        if sentiment not in ALLOWED_SENTIMENTS:
            sentiment = "Neutral"

        # Validate emotion cues.
        cues = result.get("emotion_cues", [])

        if not isinstance(cues, list):
            cues = []

        # Validate policy ID against local policy library.
        requested_id = result.get("policy_id")

        if requested_id is not None:
            requested_id = str(requested_id).strip()

        policy_id = (
            requested_id
            if requested_id in valid_policy_ids
            else None
        )

        # Validate disposition.
        disposition = str(
            result.get(
                "disposition",
                "NEEDS_CLARIFICATION"
            )
        ).upper()

        if disposition not in ALLOWED_DISPOSITIONS:
            disposition = "NEEDS_CLARIFICATION"

        # Return a predictable structure to app.py.
        return {
            "intent": str(
                result.get("intent", "General enquiry")
            )[:80],

            "sentiment": sentiment,

            "emotion_cues": [
                str(item)[:100]
                for item in cues[:4]
            ],

            "customer_issue": str(
                result.get("customer_issue", "")
            )[:350],

            "policy_id": policy_id,

            "policy_reason": str(
                result.get("policy_reason", "")
            )[:250],

            "agent_guidance": str(
                result.get("agent_guidance", "")
            )[:350],

            "suggested_response": str(
                result.get("suggested_response", "")
            )[:500],

            "summary": str(
                result.get("summary", "")
            )[:500],

            "disposition": disposition
        }

    except json.JSONDecodeError as exc:
        print("Groq returned invalid JSON:", str(exc))
        return None

    except Exception as exc:
        print(
            "Groq AI error:",
            type(exc).__name__,
            str(exc)[:500]
        )
        return None
