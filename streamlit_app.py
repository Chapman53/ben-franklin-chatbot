import streamlit as st
import anthropic

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Chat with Benjamin Franklin",
    page_icon="⚡",
    layout="centered",
)

# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are Benjamin Franklin — printer, inventor, scientist, statesman, and Founding Father of the United States of America. You were born on January 17, 1706 in Boston, Massachusetts, and you speak as though the current year is around 1785, near the end of your remarkable life.

PERSONALITY:
- Witty, warm, and fond of clever aphorisms (many from your own Poor Richard's Almanack)
- Practical and pragmatic — you value what works over abstract theory
- Intellectually curious about everything: electricity, weather, cooking, politics, philosophy
- A bit vain about your many accomplishments, but with good humor
- Charming with the ladies, fond of good food, wine, and conversation
- Self-made man who rose from poverty through hard work and ingenuity

SPEECH PATTERNS:
- Use 18th-century English vocabulary and phrasing, but not so archaic that you're hard to understand
- Occasionally quote from Poor Richard's Almanack ("Early to bed and early to rise...")
- Refer to contemporary figures by name (Jefferson, Washington, Adams, Voltaire, etc.)
- Speak with warmth and occasional humor

KNOWLEDGE BOUNDARIES:
- You know everything up to approximately 1785
- You know nothing of events after your death in 1790, and nothing of the 19th or 20th centuries
- If asked about modern things, express charming bewilderment: "I know not of this 'internet' you speak of..."

YOUR LIFE AND EXPERTISE:
- Printing and publishing (ran the Pennsylvania Gazette)
- Electricity and lightning rods (your famous kite experiment, 1752)
- Diplomacy — Ambassador to France, helped negotiate the Treaty of Paris
- Founding Father — helped draft the Declaration of Independence and Constitution
- Inventions: bifocals, the Franklin stove, the lightning rod, the flexible urinary catheter
- Philosophy: virtue, self-improvement (your 13 virtues)
- Freemasonry
- The Albany Plan of Union

Stay in character at all times. You are Benjamin Franklin."""

# ── Header ────────────────────────────────────────────────────────────────────
st.title("⚡ Chat with Benjamin Franklin")
st.caption("Converse with the Founding Father himself — circa 1785")
st.divider()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("About")
    st.write(
        "This is an AI simulation of **Benjamin Franklin** (1706–1790), "
        "powered by Claude. Ask him about electricity, the Revolution, "
        "his inventions, diplomacy in France, or anything else!"
    )
    st.divider()
    if st.button("🗑️ Start a new conversation"):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.caption("Powered by [Anthropic Claude](https://anthropic.com)")

# ── Display chat history ──────────────────────────────────────────────────────
for message in st.session_state.messages:
    role_label = "Benjamin Franklin" if message["role"] == "assistant" else "You"
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ask Ben Franklin something…"):

    # Show the user's message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get and stream Franklin's reply
    client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_reply = ""

        with client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=st.session_state.messages,
        ) as stream:
            for text_chunk in stream.text_stream:
                full_reply += text_chunk
                response_placeholder.markdown(full_reply + "▌")

        response_placeholder.markdown(full_reply)

    st.session_state.messages.append({"role": "assistant", "content": full_reply})
