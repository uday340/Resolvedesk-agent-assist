
import streamlit as st
import pandas as pd
from datetime import datetime
from pathlib import Path
import json

from ai_engine import analyze_conversation


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ResolveDesk | Agent Assist",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# THEME
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --ink:#17233b;
    --muted:#73809a;
    --line:#e7ebf2;
    --navy:#111c32;
    --blue:#4568e8;
    --pale:#f5f7fb;
}

html, body, [class*="css"] {
    font-family:'DM Sans',sans-serif;
}

.stApp {
    background:#f5f7fb;
    color:var(--ink);
}

header[data-testid="stHeader"] {
    background:transparent;
}

.block-container {
    padding-top:1.35rem;
    padding-bottom:2.5rem;
    max-width:1600px;
}

section[data-testid="stSidebar"] {
    background:#111c32;
    border-right:1px solid #26334b;
}

section[data-testid="stSidebar"] * {
    color:#e9eef8 !important;
}

section[data-testid="stSidebar"] .stButton button {
    background:#263653;
    border:1px solid #354563;
    color:#fff !important;
    border-radius:10px;
}

section[data-testid="stSidebar"] .stButton button:hover {
    background:#344767;
    border-color:#5875a8;
}

.brand {
    display:flex;
    align-items:center;
    gap:11px;
    padding:9px 4px 24px;
}

.brand-mark {
    width:38px;
    height:38px;
    border-radius:12px;
    background:linear-gradient(135deg,#7390ff,#425bd7);
    display:flex;
    align-items:center;
    justify-content:center;
    color:white;
    font-size:20px;
    font-weight:800;
    box-shadow:0 7px 18px #263d8b66;
}

.brand-name {
    font-family:Manrope,sans-serif;
    font-weight:800;
    font-size:19px;
    letter-spacing:-.5px;
    color:white;
}

.brand-sub {
    color:#8fa0bd;
    font-size:10px;
    letter-spacing:1.7px;
    text-transform:uppercase;
    margin-top:1px;
}

.nav-label {
    color:#8292ae;
    font-size:10px;
    letter-spacing:1.5px;
    text-transform:uppercase;
    font-weight:700;
    margin:13px 0 7px 5px;
}

.side-note {
    color:#9ba9c0;
    font-size:12px;
    line-height:1.6;
    padding:12px;
    background:#1b2942;
    border:1px solid #2c3a54;
    border-radius:12px;
    margin-top:20px;
}

.topline {
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:18px;
}

.eyebrow {
    color:#71809a;
    font-size:11px;
    font-weight:700;
    letter-spacing:1.6px;
    text-transform:uppercase;
}

.page-title {
    font-family:Manrope,sans-serif;
    font-size:29px;
    font-weight:800;
    letter-spacing:-1.1px;
    color:#17233b;
    margin:2px 0 0;
}

.sub-title {
    color:#7a879d;
    font-size:13px;
    margin-top:3px;
}

.pill {
    display:inline-flex;
    align-items:center;
    gap:7px;
    padding:7px 11px;
    border-radius:30px;
    background:#eaf7f0;
    color:#168451;
    font-size:11px;
    font-weight:700;
    border:1px solid #d5efdf;
}

.dot {
    width:7px;
    height:7px;
    border-radius:50%;
    background:#22b573;
    display:inline-block;
}

.metric {
    background:white;
    border:1px solid #e7ebf2;
    border-radius:15px;
    padding:15px 17px;
    min-height:95px;
    box-shadow:0 2px 8px #1c31500a;
}

.metric-label {
    color:#8290a5;
    font-size:11px;
    font-weight:700;
    text-transform:uppercase;
    letter-spacing:1px;
}

.metric-value {
    color:#17233b;
    font-family:Manrope,sans-serif;
    font-size:25px;
    font-weight:800;
    margin-top:5px;
}

.metric-foot {
    color:#8a96a9;
    font-size:11px;
    margin-top:1px;
}

.panel {
    background:white;
    border:1px solid #e7ebf2;
    border-radius:16px;
    padding:18px 19px;
    box-shadow:0 3px 12px #1c315008;
    margin-bottom:14px;
}

.panel-title {
    font-family:Manrope,sans-serif;
    color:#1c2941;
    font-weight:800;
    font-size:15px;
}

.panel-caption {
    color:#8a96a9;
    font-size:11px;
    margin-top:3px;
}

.section-rule {
    border-top:1px solid #edf0f5;
    margin:14px 0;
}

.customer-bubble {
    background:#f0f4ff;
    border:1px solid #e0e8ff;
    border-radius:14px 14px 14px 4px;
    padding:12px 14px;
    margin:8px 0 10px 0;
    max-width:94%;
}

.agent-bubble {
    background:#f7f8fa;
    border:1px solid #e9edf2;
    border-radius:14px 14px 4px 14px;
    padding:12px 14px;
    margin:8px 0 10px auto;
    max-width:94%;
}

.bubble-meta {
    color:#8491a5;
    font-size:10px;
    font-weight:700;
    text-transform:uppercase;
    letter-spacing:.8px;
    margin-bottom:5px;
}

.bubble-text {
    color:#27354d;
    font-size:13px;
    line-height:1.55;
}

.alert-card {
    background:#fff8ed;
    border:1px solid #f7e2bd;
    border-radius:12px;
    padding:12px 13px;
    margin:9px 0;
}

.alert-title {
    color:#9b5a0c;
    font-weight:800;
    font-size:12px;
}

.alert-body {
    color:#805b2d;
    font-size:12px;
    line-height:1.5;
    margin-top:3px;
}

.success-card {
    background:#eff9f3;
    border:1px solid #d7efdf;
    border-radius:12px;
    padding:12px 13px;
    margin:9px 0;
}

.success-title {
    color:#18784a;
    font-weight:800;
    font-size:12px;
}

.suggestion {
    background:#f3f6ff;
    border:1px solid #e0e7ff;
    border-radius:12px;
    padding:13px 14px;
    color:#34466e;
    font-size:13px;
    line-height:1.6;
    margin-top:8px;
}

.tag {
    display:inline-block;
    border-radius:6px;
    padding:4px 8px;
    font-size:10px;
    font-weight:800;
    letter-spacing:.3px;
    margin-right:5px;
}

.tag-blue {
    background:#edf1ff;
    color:#4964ca;
}

.tag-green {
    background:#e9f7ef;
    color:#1d8754;
}

.tag-amber {
    background:#fff4df;
    color:#a56a14;
}

.stButton button {
    border-radius:10px;
    font-weight:700;
    min-height:40px;
}

.stTextArea textarea,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius:10px;
}

div[data-testid="stTabs"] button {
    font-weight:700;
    color:#74819a;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color:#4568e8;
}

div[data-testid="stAlert"] {
    border-radius:12px;
}

div[data-testid="stExpander"] {
    border:1px solid #e7ebf2;
    border-radius:12px;
    background:white;
}

footer {
    visibility:hidden;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD LOCAL POLICIES
# ============================================================

POLICIES_PATH = Path(__file__).parent / "data" / "policies.json"

with open(POLICIES_PATH, "r", encoding="utf-8") as file:
    POLICIES = json.load(file)


# ============================================================
# LOCAL INTENT FALLBACK
# ============================================================

def detect_intent(text):

    t = text.lower()

    rules = [
        (
            "Duplicate payment",
            [
                "charged twice",
                "paid twice",
                "double payment",
                "duplicate payment",
                "two times",
                "twice"
            ]
        ),
        (
            "Refund request",
            ["refund", "money back", "reimburse"]
        ),
        (
            "Order cancellation",
            [
                "cancel order",
                "cancel my order",
                "cancellation",
                "stop the order"
            ]
        ),
        (
            "Delivery issue",
            [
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
                "haven't received",
                "have not received",
                "order delay",
                "delivery delay",
                "package hasn't come",
                "package has not come",
                "parcel not arrived"
            ]
        ),
        (
            "Damaged / defective item",
            [
                "damaged",
                "broken",
                "defective",
                "not working",
                "faulty"
            ]
        ),
        (
            "Account verification",
            [
                "verify my account",
                "identity",
                "otp",
                "verification"
            ]
        ),
        (
            "Billing enquiry",
            ["bill", "invoice", "billing", "payment"]
        )
    ]

    for intent, words in rules:
        if any(word in t for word in words):
            return intent

    return "General enquiry"


# ============================================================
# EMOTION FALLBACK
# ============================================================

def emotion_cues(text):

    t = text.lower()
    cues = []

    if any(x in t for x in [
        "angry",
        "furious",
        "unacceptable",
        "ridiculous",
        "worst",
        "complaint",
        "very frustrated",
        "disappointed"
    ]):
        cues.append(("High frustration", "high"))

    if any(x in t for x in [
        "again",
        "still waiting",
        "nobody helped",
        "third time",
        "already called",
        "waiting for five days",
        "waiting for 5 days",
        "five days",
        "5 days",
        "not arrived",
        "has not arrived",
        "hasn't arrived",
        "not received"
    ]):
        cues.append(("Repeated contact / rising frustration", "medium"))

    if any(x in t for x in [
        "urgent",
        "immediately",
        "right now",
        "as soon as possible"
    ]):
        cues.append(("Urgency detected", "medium"))

    if any(x in t for x in [
        "please help",
        "worried",
        "confused",
        "don't understand"
    ]):
        cues.append(("Needs reassurance", "low"))

    return cues


# ============================================================
# LOCAL POLICY FALLBACK
# ============================================================

def find_policy(intent, text):

    corpus = " ".join([intent, text]).lower()

    scored = []

    for policy in POLICIES:

        score = sum(
            1
            for term in policy["keywords"]
            if term.lower() in corpus
        )

        if policy["intent"].lower() == intent.lower():
            score += 4

        scored.append((score, policy))

    scored.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return (
        scored[0][1]
        if scored and scored[0][0] > 0
        else None
    )


# ============================================================
# POLICY LOOKUP BY AI ID
# ============================================================

def get_policy_by_id(policy_id):

    if not policy_id:
        return None

    return next(
        (
            policy
            for policy in POLICIES
            if policy.get("id") == policy_id
        ),
        None
    )


# ============================================================
# COMPLIANCE CHECKS
# ============================================================

def compliance_checks(transcript):

    customer_text = " ".join(
        item["text"].lower()
        for item in transcript
        if item["speaker"] == "Customer"
    )

    agent_text = " ".join(
        item["text"].lower()
        for item in transcript
        if item["speaker"] == "Agent"
    )

    flags = []

    if any(k in customer_text for k in [
        "refund",
        "account",
        "payment",
        "address",
        "personal details",
        "order status"
    ]):

        verification_terms = [
            "verified",
            "verification complete",
            "identity confirmed",
            "authenticated",
            "otp confirmed"
        ]

        if not any(v in agent_text for v in verification_terms):

            flags.append((
                "Verify identity before discussing account details",
                "The conversation includes account or payment information, but no verification confirmation was detected. Ask the customer to complete the approved verification process before disclosing account-specific details."
            ))

    risky = [
        "guarantee you will get",
        "definitely refund today",
        "share your password",
        "tell me your otp",
        "send me your full card"
    ]

    if any(x in agent_text for x in risky):

        flags.append((
            "Potentially unsafe commitment or data request",
            "Review this agent statement. Do not request passwords or one-time passcodes, and do not promise an outcome or timeline unless the approved policy explicitly permits it."
        ))

    return flags


# ============================================================
# SUGGESTED RESPONSE
# ============================================================

def get_suggestion(intent, policy, transcript, ai_result=None):

    if ai_result and policy:

        response = ai_result.get("suggested_response", "")

        if response.strip():
            return response

    if not policy:

        return (
            "I want to make sure I give you accurate information. "
            "Could you please share a little more detail so I can "
            "identify the right process?"
        )

    return policy.get(
        "suggested_phrase",
        "I’ll review the details and guide you through the approved next steps."
    )


# ============================================================
# CALL SUMMARY
# ============================================================

def build_summary(
    transcript,
    intent,
    policy,
    flags,
    ai_result=None
):

    if not transcript:
        return "No conversation has been recorded yet."

    if ai_result:

        ai_summary = ai_result.get("summary", "")

        if ai_summary.strip():
            return ai_summary

    customer = [
        item["text"]
        for item in transcript
        if item["speaker"] == "Customer"
    ]

    agent = [
        item["text"]
        for item in transcript
        if item["speaker"] == "Agent"
    ]

    issue = (
        customer[-1]
        if customer
        else "Customer issue not captured."
    )

    status = (
        "Needs follow-up"
        if flags
        else (
            "Policy guidance provided"
            if policy
            else "Needs clarification"
        )
    )

    return (
        f"Customer contacted support regarding: {intent}. "
        f"Latest customer context: {issue} "
        f"Agent responses recorded: {len(agent)}. "
        f"Compliance flags: {len(flags)}. "
        f"Recommended disposition: {status}."
    )


# ============================================================
# METRIC COMPONENT
# ============================================================

def metric(label, value, foot):

    st.markdown(
        f"""
        <div class="metric">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-foot">{foot}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# SESSION STATE
# ============================================================

if "transcript" not in st.session_state:
    st.session_state.transcript = []

if "call_started" not in st.session_state:
    st.session_state.call_started = datetime.now().strftime("%H:%M:%S")

if "customer_name" not in st.session_state:
    st.session_state.customer_name = "Alex Morgan"

if "case_id" not in st.session_state:
    st.session_state.case_id = "CS-20481"

if "ai_analysis_cache_key" not in st.session_state:
    st.session_state.ai_analysis_cache_key = None

if "ai_analysis_cache" not in st.session_state:
    st.session_state.ai_analysis_cache = None


# ============================================================
# AI ANALYSIS WITH SESSION CACHE
# ============================================================

latest_customer = next(
    (
        item["text"]
        for item in reversed(st.session_state.transcript)
        if item["speaker"] == "Customer"
    ),
    ""
)

transcript_key = json.dumps(
    st.session_state.transcript,
    sort_keys=True,
    ensure_ascii=False
)

if latest_customer:

    if transcript_key != st.session_state.ai_analysis_cache_key:

        st.session_state.ai_analysis_cache = analyze_conversation(
            st.session_state.transcript,
            POLICIES
        )

        st.session_state.ai_analysis_cache_key = transcript_key

    ai_result = st.session_state.ai_analysis_cache

else:

    ai_result = None


# ============================================================
# SELECT POLICY
# ============================================================

local_intent = (
    detect_intent(latest_customer)
    if latest_customer
    else "Awaiting customer input"
)

if ai_result:

    intent = ai_result.get("intent") or local_intent

    # Use the validated policy ID selected by AI.
    policy = get_policy_by_id(
        ai_result.get("policy_id")
    )

    # Do not silently select an unrelated local policy
    # when AI analysis has completed but found no match.

else:

    intent = local_intent

    # Local fallback when the AI service is unavailable.
    policy = (
        find_policy(intent, latest_customer)
        if latest_customer
        else None
    )


# ============================================================
# EMOTION AND COMPLIANCE
# ============================================================

if ai_result:

    cues = [
        (cue, "medium")
        for cue in ai_result.get("emotion_cues", [])
    ]

    sentiment = ai_result.get("sentiment", "Neutral")

else:

    cues = (
        emotion_cues(latest_customer)
        if latest_customer
        else []
    )

    sentiment = (
        "Concerned"
        if cues
        else "Neutral"
    )

flags = compliance_checks(
    st.session_state.transcript
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            <div class="brand-mark">◈</div>
            <div>
                <div class="brand-name">ResolveDesk</div>
                <div class="brand-sub">Intelligent Agent Workspace</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="nav-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Live Assist",
            "Call Review",
            "Policy Library",
            "System Overview"
        ],
        label_visibility="collapsed"
    )

    st.markdown(
        '<div class="nav-label">CURRENT SESSION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div style="
            background:#1b2942;
            border:1px solid #2c3a54;
            border-radius:12px;
            padding:12px;
        ">
            <div style="font-size:10px;color:#8fa0bd;letter-spacing:1px;">
                CASE ID
            </div>
            <div style="font-weight:800;font-size:15px;color:white;margin:3px 0 9px;">
                {st.session_state.case_id}
            </div>
            <div style="font-size:10px;color:#8fa0bd;letter-spacing:1px;">
                CUSTOMER
            </div>
            <div style="font-weight:700;color:white;margin-top:3px;">
                {st.session_state.customer_name}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("")

    if st.button(
        "＋  Start new session",
        use_container_width=True
    ):

        st.session_state.transcript = []
        st.session_state.ai_analysis_cache = None
        st.session_state.ai_analysis_cache_key = None
        st.session_state.call_started = datetime.now().strftime("%H:%M:%S")
        st.session_state.case_id = (
            f"CS-{datetime.now().strftime('%H%M%S')}"
        )

        st.rerun()

    if st.button(
        "↻  Load billing demo",
        use_container_width=True
    ):

        st.session_state.transcript = [
            {
                "speaker": "Customer",
                "text": "I paid my electricity bill twice and two amounts were deducted. I am really frustrated because nobody has helped me yet.",
                "time": "10:42:08"
            },
            {
                "speaker": "Agent",
                "text": "I’m sorry for the inconvenience. I’ll review the payment issue and guide you through the next steps.",
                "time": "10:42:19"
            }
        ]

        st.rerun()

    if st.button(
        "⚠  Load compliance demo",
        use_container_width=True
    ):

        st.session_state.transcript = [
            {
                "speaker": "Customer",
                "text": "Can you tell me the status of my recent payment?",
                "time": "10:42:08"
            },
            {
                "speaker": "Agent",
                "text": "Your payment is showing as pending. I guarantee you will get a refund today.",
                "time": "10:42:19"
            }
        ]

        st.rerun()

    st.markdown(
        """
        <div class="side-note">
            <b>Agent guidance</b><br/>
            Use synthetic customer details during demos.
            Always follow your organisation’s approved policy
            and verification process.
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="topline">
        <div>
            <div class="eyebrow">
                CUSTOMER EXPERIENCE PLATFORM / AGENT DESK
            </div>
            <div class="page-title">
                Good afternoon, Agent
            </div>
            <div class="sub-title">
                Your intelligent workspace for faster,
                safer customer conversations.
            </div>
        </div>
        <div class="pill">
            <span class="dot"></span>
            WORKSPACE READY
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

total = len(st.session_state.transcript)

flag_count = len(flags)

a, b, c, d = st.columns(4)

with a:
    metric(
        "Conversation turns",
        total,
        "Messages captured in this session"
    )

with b:
    metric(
        "Risk alerts",
        flag_count,
        "Potential checks requiring attention"
    )

with c:
    metric(
        "Policy records",
        len(POLICIES),
        "Available in local policy library"
    )

with d:
    metric(
        "Session started",
        st.session_state.call_started,
        "Local session time"
    )

st.markdown(
    "<div style='height:8px'></div>",
    unsafe_allow_html=True
)


# ============================================================
# PAGE 1: LIVE ASSIST
# ============================================================

if page == "Live Assist":

    left, right = st.columns(
        [1.13, .87],
        gap="large"
    )

    # --------------------------------------------------------
    # LEFT: CONVERSATION
    # --------------------------------------------------------

    with left:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Live conversation</div>
                <div class="panel-caption">
                    Add transcript turns as they arrive from speech-to-text.
                </div>
                <div class="section-rule"></div>
            """,
            unsafe_allow_html=True
        )

        if st.session_state.transcript:

            for item in st.session_state.transcript:

                cls = (
                    "customer-bubble"
                    if item["speaker"] == "Customer"
                    else "agent-bubble"
                )

                st.markdown(
                    f"""
                    <div class="{cls}">
                        <div class="bubble-meta">
                            {item["speaker"]} · {item["time"]}
                        </div>
                        <div class="bubble-text">
                            {item["text"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.markdown(
                """
                <div style="
                    padding:30px 12px;
                    text-align:center;
                    color:#9aa5b7;
                ">
                    <div style="font-size:28px;margin-bottom:8px;">◌</div>
                    <b style="color:#596780;">No transcript yet</b>
                    <div style="font-size:12px;margin-top:4px;">
                        Add the first customer or agent message below,
                        or load a demo session.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        with st.form(
            "turn_form",
            clear_on_submit=True
        ):

            st.markdown("**Add conversation turn**")

            x, y = st.columns([.34, .66])

            with x:

                speaker = st.selectbox(
                    "Speaker",
                    ["Customer", "Agent"]
                )

            with y:

                message = st.text_input(
                    "Transcript message",
                    placeholder="Type the latest speech-to-text transcript..."
                )

            submitted = st.form_submit_button(
                "＋ Add turn to conversation",
                use_container_width=True
            )

            if submitted:

                if message.strip():

                    st.session_state.transcript.append({
                        "speaker": speaker,
                        "text": message.strip(),
                        "time": datetime.now().strftime("%H:%M:%S")
                    })

                    st.rerun()

                else:

                    st.warning(
                        "Enter a transcript message before adding a turn."
                    )

        if st.session_state.transcript:

            if st.button(
                "Clear conversation",
                type="secondary"
            ):

                st.session_state.transcript = []
                st.session_state.ai_analysis_cache = None
                st.session_state.ai_analysis_cache_key = None

                st.rerun()

    # --------------------------------------------------------
    # RIGHT: AI UNDERSTANDING
    # --------------------------------------------------------

    with right:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">AI understanding</div>
                <div class="panel-caption">
                    Context extracted from the customer conversation.
                </div>
                <div class="section-rule"></div>
            """,
            unsafe_allow_html=True
        )

        if ai_result:

            st.markdown(
                '<span class="tag tag-green">GROQ AI ACTIVE</span>',
                unsafe_allow_html=True
            )

            issue = ai_result.get(
                "customer_issue",
                ""
            )

            if issue:
                st.write(issue)

        else:

            st.markdown(
                '<span class="tag tag-amber">LOCAL FALLBACK</span>',
                unsafe_allow_html=True
            )

            st.caption(
                "AI analysis is unavailable. Local rule-based guidance is being used."
            )

        st.markdown(
            f"""
            <div style="margin-top:10px;">
                <span class="tag tag-blue">INTENT</span>
                <b style="font-size:13px;">{intent}</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style="margin-top:10px;">
                <span class="tag tag-green">SENTIMENT</span>
                <span style="font-size:12px;color:#4b5870;">
                    {sentiment}
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

        if cues:

            st.markdown(
                "<div style='height:8px'></div>",
                unsafe_allow_html=True
            )

            for cue, level in cues:

                st.markdown(
                    f"""
                    <span class="tag tag-amber">
                        {level.upper()}
                    </span>
                    <span style="font-size:12px;color:#4b5870;">
                        {cue}
                    </span>
                    """,
                    unsafe_allow_html=True
                )

        elif latest_customer:

            st.caption(
                "No strong distress cue detected."
            )

        else:

            st.caption(
                "Waiting for customer input."
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # RECOMMENDED NEXT STEP
        # ----------------------------------------------------

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Recommended next step</div>
                <div class="panel-caption">
                    Guidance based on AI analysis and the local policy library.
                </div>
                <div class="section-rule"></div>
            """,
            unsafe_allow_html=True
        )

        if policy:

            st.markdown(
                f"""
                <span class="tag tag-green">POLICY MATCH</span>
                <b style="font-size:13px;">
                    {policy["title"]}
                </b>
                """,
                unsafe_allow_html=True
            )

            st.caption(
                f'Policy ID: {policy["id"]}'
            )

            if ai_result and ai_result.get("policy_reason"):

                st.caption(
                    "AI matching reason: "
                    + ai_result["policy_reason"]
                )

            for step in policy["steps"]:

                st.markdown(
                    f"""
                    <div style="
                        font-size:12px;
                        color:#526078;
                        padding:5px 0;
                    ">
                        • {step}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.info(
                "No sufficiently relevant policy was found. "
                "Ask a clarifying question or consult a supervisor instead of guessing."
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # SUGGESTED RESPONSE
        # ----------------------------------------------------

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Suggested response</div>
                <div class="panel-caption">
                    Suggested wording for the agent to review before using.
                </div>
            """,
            unsafe_allow_html=True
        )

        phrase = get_suggestion(
            intent,
            policy,
            st.session_state.transcript,
            ai_result
        )

        st.markdown(
            f'<div class="suggestion">“{phrase}”</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # COMPLIANCE MONITOR
        # ----------------------------------------------------

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Compliance monitor</div>
                <div class="panel-caption">
                    Potential risks inferred from transcript wording.
                </div>
            """,
            unsafe_allow_html=True
        )

        if flags:

            for title, body in flags:

                st.markdown(
                    f"""
                    <div class="alert-card">
                        <div class="alert-title">
                            ⚠ {title}
                        </div>
                        <div class="alert-body">
                            {body}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.markdown(
                """
                <div class="success-card">
                    <div class="success-title">
                        ✓ No current risk signals
                    </div>
                    <div style="
                        font-size:11px;
                        color:#5b8a70;
                        margin-top:3px;
                    ">
                        Continue following the approved verification
                        and disclosure process.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )


# ============================================================
# PAGE 2: CALL REVIEW
# ============================================================

elif page == "Call Review":

    st.markdown(
        """
        <div class="panel">
            <div class="panel-title">Post-call quality review</div>
            <div class="panel-caption">
                AI conversation recap, disposition and review checklist.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    customer_text = " ".join(
        item["text"]
        for item in st.session_state.transcript
        if item["speaker"] == "Customer"
    )

    review_intent = (
        ai_result.get("intent", local_intent)
        if ai_result
        else (
            detect_intent(customer_text)
            if customer_text
            else "No issue captured"
        )
    )

    review_policy = (
        get_policy_by_id(ai_result.get("policy_id"))
        if ai_result
        else (
            find_policy(review_intent, customer_text)
            if customer_text
            else None
        )
    )

    review_flags = compliance_checks(
        st.session_state.transcript
    )

    summary = build_summary(
        st.session_state.transcript,
        review_intent,
        review_policy,
        review_flags,
        ai_result
    )

    if ai_result:

        disposition = ai_result.get(
            "disposition",
            "NEEDS_CLARIFICATION"
        )

    else:

        disposition = (
            "FOLLOW_UP_REQUIRED"
            if review_flags or not review_policy
            else "GUIDANCE"
        )

    p, q, r = st.columns(3)

    with p:

        metric(
            "Turns captured",
            len(st.session_state.transcript),
            "Total transcript messages"
        )

    with q:

        metric(
            "Compliance flags",
            len(review_flags),
            "Review before closing case"
        )

    with r:

        metric(
            "Disposition",
            disposition.replace("_", " "),
            "Suggested classification"
        )

    col1, col2 = st.columns(
        [1.15, .85],
        gap="large"
    )

    with col1:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Call summary</div>
                <div class="section-rule"></div>
            """,
            unsafe_allow_html=True
        )

        st.write(summary)

        if review_policy:

            st.caption(
                f'Linked policy: {review_policy["id"]} — '
                f'{review_policy["title"]}'
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Transcript export</div>
                <div class="panel-caption">
                    Download the captured conversation for review.
                </div>
            """,
            unsafe_allow_html=True
        )

        if st.session_state.transcript:

            df = pd.DataFrame(
                st.session_state.transcript
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download transcript CSV",
                df.to_csv(index=False).encode("utf-8"),
                "call_transcript.csv",
                "text/csv"
            )

        else:

            st.info(
                "There is no transcript to export yet."
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Quality checklist</div>
                <div class="panel-caption">
                    Supervisor review items.
                </div>
                <div class="section-rule"></div>
            """,
            unsafe_allow_html=True
        )

        checks = [
            "Customer issue clearly identified",
            "Identity verification completed where required",
            "Policy guidance followed",
            "No unsupported promise or disclosure",
            "Next action communicated to customer"
        ]

        for item in checks:

            st.checkbox(
                item,
                key="qa_" + item
            )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="panel">
                <div class="panel-title">Disposition details</div>
            """,
            unsafe_allow_html=True
        )

        st.code(disposition)

        st.download_button(
            "Download call summary",
            summary.encode("utf-8"),
            "call_summary.txt",
            "text/plain"
        )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )


# ============================================================
# PAGE 3: POLICY LIBRARY
# ============================================================

elif page == "Policy Library":

    st.markdown(
        """
        <div class="panel">
            <div class="panel-title">Policy & SOP library</div>
            <div class="panel-caption">
                Searchable sample procedures used by the copilot.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    query = st.text_input(
        "Search policies",
        placeholder="Search refund, verification, delivery, cancellation..."
    )

    filtered = []

    for p in POLICIES:

        blob = (
            p["title"]
            + " "
            + p["intent"]
            + " "
            + " ".join(p["keywords"])
            + " "
            + " ".join(p["steps"])
        ).lower()

        if not query or query.lower() in blob:

            filtered.append(p)

    for p in filtered:

        with st.expander(
            f'{p["title"]}  ·  {p["intent"]}'
        ):

            st.caption(
                "Illustrative policy record — replace with your organisation's approved SOP before production use."
            )

            st.markdown(
                f'**Policy ID: {p["id"]}**'
            )

            st.markdown(
                "**Recommended steps**"
            )

            for step in p["steps"]:

                st.markdown(
                    f"- {step}"
                )

            st.markdown(
                "**Suggested customer wording**"
            )

            st.info(
                p["suggested_phrase"]
            )

    if not filtered:

        st.warning(
            "No matching policy record found. "
            "The copilot should ask for clarification "
            "or route the case to a supervisor."
        )


# ============================================================
# PAGE 4: SYSTEM OVERVIEW
# ============================================================

else:

    st.markdown(
        """
        <div class="panel">
            <div class="panel-title">How the workspace works</div>
            <div class="panel-caption">
                A transparent view of the AI processing pipeline
                and current capabilities.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    stages = [
        (
            "01",
            "Transcript input",
            "Speaker-labelled customer and agent messages are added as conversation turns."
        ),
        (
            "02",
            "AI context analysis",
            "Groq AI analyses the conversation for customer intent, sentiment, emotion cues and issue context."
        ),
        (
            "03",
            "AI policy selection",
            "AI selects a matching policy ID from the local JSON policy library. The original local policy supplies all SOP steps."
        ),
        (
            "04",
            "Agent guidance",
            "The workspace displays local policy steps, AI-suggested wording and deterministic compliance alerts."
        ),
        (
            "05",
            "Call wrap-up",
            "The AI generates a conversation summary and suggested disposition for agent review."
        )
    ]

    for number, title, description in stages:

        st.markdown(
            f"""
            <div class="panel" style="
                display:flex;
                gap:16px;
                align-items:flex-start;
            ">
                <div style="
                    min-width:40px;
                    height:40px;
                    border-radius:12px;
                    background:#edf1ff;
                    color:#4b65d2;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    font-weight:800;
                ">
                    {number}
                </div>
                <div>
                    <div class="panel-title">{title}</div>
                    <div style="
                        font-size:12px;
                        color:#7c899f;
                        margin-top:4px;
                    ">
                        {description}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        <div class="panel">
            <div class="panel-title">Current implementation notes</div>
            <div class="section-rule"></div>
            <ul style="
                font-size:12px;
                color:#65728a;
                line-height:1.8;
            ">
                <li>
                    Groq AI is used for conversation understanding,
                    semantic policy selection, suggested wording
                    and call summaries.
                </li>
                <li>
                    The local JSON policy library is the source
                    of truth for recommended SOP steps.
                </li>
                <li>
                    Deterministic Python checks provide additional
                    compliance warning signals.
                </li>
                <li>
                    Transcript turns are entered manually;
                    automatic microphone capture and telephony
                    streaming are not included.
                </li>
                <li>
                    Emotion and compliance signals are decision-support
                    indicators, not definitive assessments or
                    legal compliance certification.
                </li>
                <li>
                    Policy records are illustrative sample content.
                    Replace them with organisation-approved documents
                    before real deployment.
                </li>
                <li>
                    Do not enter real payment credentials,
                    passwords, OTPs or sensitive personal information
                    into a demo.
                </li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )
