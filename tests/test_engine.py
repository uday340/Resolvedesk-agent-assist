
from engine import detect_intent, find_policy, compliance_checks


def test_duplicate_payment_intent_and_policy():
    text = "I paid twice and got charged twice"
    intent = detect_intent(text)

    assert intent == "Duplicate payment"
    policy = find_policy(intent, text)
    assert policy is not None
    assert policy["id"] == "P-001"


def test_unknown_issue_fails_safely():
    text = "Can you explain an unrelated service?"
    intent = detect_intent(text)

    assert find_policy(intent, text) is None


def test_missing_verification_flag():
    turns = [
        {"speaker": "Customer", "text": "Please check my payment status"},
        {"speaker": "Agent", "text": "I can see the transaction"}
    ]

    assert "verification" in compliance_checks(turns)


def test_verification_phrase_reduces_flag():
    turns = [
        {"speaker": "Customer", "text": "Please check my payment status"},
        {"speaker": "Agent", "text": "Identity verification completed. I can now check."}
    ]

    assert "verification" not in compliance_checks(turns)


def test_unsafe_agent_statement_flag():
    turns = [
        {"speaker": "Customer", "text": "I need a refund"},
        {"speaker": "Agent", "text": "I guarantee you will get a refund today"}
    ]

    assert "unsafe_statement" in compliance_checks(turns)


def test_delivery_issue_detected():
    text = "My order has not arrived. I have been waiting for five days."
    intent = detect_intent(text)

    assert intent == "Delivery issue"
    policy = find_policy(intent, text)
    assert policy is not None
    assert policy["id"] == "P-005"
