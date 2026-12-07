
import streamlit as st

from agents.email_agent import EmailDraftingAgent
from config.settings import get_settings

st.title("Email Drafting Assistant")

request = st.text_area("Enter your email requirements")

tone = st.selectbox(
    "Tone",
    ["Professional", "Friendly", "Formal", "Polite", "Assertive", "Apologetic"]
)

length = st.selectbox(
    "Length",
    ["Short", "Medium", "Detailed"]
)

if st.button("Generate Email"):
    if request.strip():
        settings = get_settings()
        agent = EmailDraftingAgent(settings)

        draft = agent.generate(
            request=request,
            tone=tone,
            length=length
        )

        if  not draft.subject=="Email Subject":
            st.write("Subject:", draft.subject)
        if not draft.body:
            st.write("Email Body:")
        st.write(draft.body)
    else:
        st.write("Please enter your email requirements.")
