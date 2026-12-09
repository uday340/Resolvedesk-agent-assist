
"""Groq-powered AI analysis and policy selection for ResolveDesk."""

import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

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


def analyze_conversation(transcript, policies=None):
    """Analyse a customer conversation using Groq AI."""

    api_key = os.getenv("GROQ_API_KEY", "").strip()

    if not api_key or not transcript:
        print("Groq unavailable: missing API key or transcript.")
        return None

    recent_turns = transcript[-16:]

    conversation_lines = []

    for turn in recent_turns:
        speaker = str(turn.get("speaker", "Unknown"))
        message = str(turn.get("text", "")).strip()

        if message:
            conversation_lines.append(f"{speaker}: {message}")

    conversation = "\n".join(conversation_lines)

    if not conversation:
        return None

    # Prepare the local policy library.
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
            "keywords": policy.get("keywords", [])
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

Return ONLY valid JSON in this format:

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

AVAILABLE POLICIES:
{policy_context}

RULES:
1. Select policy IDs only from the supplied local policies.
2. Match by meaning, not just exact keywords.
3. Return null if no policy is relevant.
4. Never invent company procedures or policy steps.
5. Never invent delivery dates, payment status or refund eligibility.
6. Never promise an unverified outcome.
7. Never request passwords, PINs or OTPs.
8. Never claim verification is complete without confirmation.
9. Ask for clarification if the issue is unclear.
10. Use concise, professional and empathetic language.
11. The local policy library is the source of truth.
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
            max_completion_tokens=1000,
            response_format={"type": "json_object"}
        )

        if not response.choices:
            print("Groq returned no choices.")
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

        # Validate policy selection.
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

    except json.JSONDecodeError:
        print("Groq returned invalid JSON.")
        return None

    except Exception as exc:
        print(
            "Groq AI error:",
            type(exc).__name__,
            str(exc)[:300]
        )
        return None
