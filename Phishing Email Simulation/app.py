import streamlit as st
import pandas as pd

from datetime import datetime
from phishing_emails import emails

st.set_page_config(page_title="Phishing Email Simulation")

st.title("📧 Phishing Email Awareness Simulation")
name = st.text_input("Enter Your Name")

# Initialize session state
if "current_email" not in st.session_state:
    st.session_state.current_email = 0
    st.session_state.score = 0

# Check if emails remain
if st.session_state.current_email < len(emails):

    email = emails[st.session_state.current_email]

    st.subheader(email["subject"])

    st.write(email["content"])

    answer = st.radio(
        "Is this email Phishing or Legitimate?",
        ["Phishing", "Legitimate"],
        key=st.session_state.current_email
    )

    if st.button("Submit"):

        if answer == email["type"]:
            st.session_state.score += 1
            st.success("✅ Correct!")
        else:
            st.error(
                f"❌ Wrong! Correct answer: {email['type']}"
            )

        st.session_state.current_email += 1

        st.rerun()

else:

    st.header("Simulation Completed")

    st.success(
        f"Final Score: {st.session_state.score}/{len(emails)}"
    )

    if st.session_state.score >= 8:
        st.success("Excellent phishing awareness!")
    elif st.session_state.score >= 5:
        st.warning("Moderate awareness. More training recommended.")
    else:
        st.error("Low awareness. Phishing training strongly recommended.")
    if name and "saved" not in st.session_state:

        result = pd.DataFrame(
            {
                "Name": [name],
                "Score": [st.session_state.score],
                "Total": [len(emails)],
                "Date": [datetime.now()]
            }
        )

        result.to_csv(
            "results.csv",
            mode="a",
            header=False,
            index=False
        )

        st.session_state.saved = True
    st.subheader("Prevention Tips")

    tips = [
        "Check sender email addresses carefully.",
        "Do not click suspicious links.",
        "Look for spelling and grammar mistakes.",
        "Verify urgent requests independently.",
        "Enable Multi-Factor Authentication (MFA)."
    ]

    for tip in tips:
        st.write("✔", tip)