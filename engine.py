
import json
from pathlib import Path


# ============================================================
# LOAD LOCAL POLICIES
# ============================================================

POLICIES_PATH = Path(__file__).parent / "data" / "policies.json"

with open(POLICIES_PATH, "r", encoding="utf-8") as file:
    POLICIES = json.load(file)


# ============================================================
# INTENT DETECTION
# ============================================================

def detect_intent(text):

    t = str(text).lower()

    rules = {
        "Duplicate payment": [
            "charged twice",
            "paid twice",
            "double payment",
            "duplicate payment",
            "two times",
            "twice",
            "deducted twice",
            "two amounts deducted"
        ],

        "Refund request": [
            "refund",
            "money back",
            "reimburse",
            "return my money"
        ],

        "Order cancellation": [
            "cancel order",
            "cancel my order",
            "cancellation",
            "stop the order"
        ],

        "Delivery issue": [
            "late delivery",
            "not delivered",
            "where is my order",
            "delivery delayed",
            "tracking",
            "not arrived",
            "has not arrived",
            "hasn't arrived",
            "still waiting",
            "waiting for my order",
            "waiting for five days",
            "waiting for 5 days",
            "five days",
            "5 days",
            "not received",
            "have not received",
            "haven't received",
            "order delay",
            "delivery delay",
            "package not arrived",
            "parcel not arrived",
            "shipment delayed"
        ],

        "Damaged / defective item": [
            "damaged",
            "broken",
            "defective",
            "not working",
            "faulty",
            "arrived damaged"
        ],

        "Account verification": [
            "verify my account",
            "identity",
            "otp",
            "verification",
            "account verification"
        ],

        "Billing enquiry": [
            "bill",
            "invoice",
            "billing",
            "payment"
        ]
    }

    for intent, terms in rules.items():

        if any(term in t for term in terms):
            return intent

    return "General enquiry"


# ============================================================
# POLICY MATCHING
# ============================================================

def find_policy(intent, text):

    corpus = f"{intent} {text}".lower()

    ranked = []

    for policy in POLICIES:

        score = 0

        # Match policy keywords.
        for term in policy.get("keywords", []):

            if term.lower() in corpus:
                score += 2

        # Match the policy intent.
        if policy.get("intent", "").lower() == intent.lower():
            score += 4

        # Extra matching for common delivery expressions.
        if policy.get("id") == "P-005":

            delivery_terms = [
                "not arrived",
                "has not arrived",
                "hasn't arrived",
                "not received",
                "five days",
                "5 days",
                "still waiting",
                "waiting for my order",
                "where is my order",
                "delivery delayed",
                "shipment delayed"
            ]

            if any(term in corpus for term in delivery_terms):
                score += 5

        ranked.append((score, policy))

    ranked.sort(
        key=lambda item: item[0],
        reverse=True
    )

    if ranked and ranked[0][0] > 0:
        return ranked[0][1]

    return None


# ============================================================
# COMPLIANCE CHECKS
# ============================================================

def compliance_checks(transcript):

    customer = " ".join(
        str(x.get("text", "")).lower()
        for x in transcript
        if x.get("speaker") == "Customer"
    )

    agent = " ".join(
        str(x.get("text", "")).lower()
        for x in transcript
        if x.get("speaker") == "Agent"
    )

    flags = []

    # Identity verification check.
    sensitive_topics = [
        "refund",
        "account",
        "payment",
        "address",
        "personal details",
        "order status"
    ]

    verification_terms = [
        "verified",
        "verification complete",
        "identity confirmed",
        "authenticated",
        "otp confirmed"
    ]

    if any(term in customer for term in sensitive_topics):

        if not any(term in agent for term in verification_terms):
            flags.append("verification")

    # Unsafe statements check.
    unsafe_terms = [
        "guarantee you will get",
        "definitely refund today",
        "share your password",
        "tell me your otp",
        "send your password",
        "send me your full card",
        "share your pin"
    ]

    if any(term in agent for term in unsafe_terms):
        flags.append("unsafe_statement")

    return flags
