from modules.chatbot import ask_ai
import streamlit as st
import modules.chatbot as chatbot

st.write("Chatbot File:", chatbot.__file__)
from modules.chatbot import ask_ai
import modules.chatbot as chatbot
st.write(chatbot.__file__)
import streamlit as st
import modules.chatbot as chatbot

st.write("Chatbot File:", chatbot.__file__)
from modules.password_checker import analyze_password
from modules.phishing_detector import analyze_url
from modules.ml_detector import predict_url
from modules.email_detector import analyze_email

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="AI Cyber Security Assistant",
    page_icon="🛡️",
    layout="wide"
)

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("🛡️ AI Cyber Security Assistant")
st.sidebar.markdown("### Navigation")

menu = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Home",
        "🔑 Password Analyzer",
        "🌐 Phishing URL Detector",
        "📧 Email Detector",
        "🤖 AI Chatbot",
        "📊 Dashboard"
    ]
)

# -------------------------
# Home Page
# -------------------------
if menu == "🏠 Home":

    st.title("🛡️ AI Cyber Security Assistant")
    st.subheader("Detect • Analyze • Protect")

    st.write("---")

    st.markdown("""
Welcome to the **AI Cyber Security Assistant**.

This project combines **Artificial Intelligence, Machine Learning, and Cyber Security**
to help users identify common online threats and improve digital security.
""")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🔑 Password Strength Analyzer")
        st.info("🌐 AI Phishing URL Detector")
        st.info("📧 Email Phishing Detection")

    with col2:
        st.success("🤖 AI Security Chatbot")
        st.success("📊 Security Dashboard")
        st.success("📄 PDF Security Reports")

    st.write("---")

    st.markdown("## 📌 Project Status")
    st.success("🟢 Development Started")
    st.progress(5)

    st.caption("Version 1.0 | Built with ❤️ using Python & Streamlit")

# -------------------------
# Password Analyzer
# -------------------------
elif menu == "🔑 Password Analyzer":

    st.title("🔑 AI Password Strength Analyzer")

    password = st.text_input(
        "Enter your password",
        type="password"
    )

    if st.button("Analyze Password"):

        if password == "":
            st.warning("Please enter a password.")

        else:
            score, strength, suggestions = analyze_password(password)

            st.subheader("Analysis Result")

            st.progress(score)

            st.metric(
                label="Security Score",
                value=f"{score}/100"
            )

            if "Weak" in strength:
                st.error(strength)

            elif "Medium" in strength:
                st.warning(strength)

            else:
                st.success(strength)

            st.subheader("Security Suggestions")

            if len(suggestions) == 0:
                st.success("Excellent! Your password follows good security practices.")
            else:
                for tip in suggestions:
                    st.write("✅", tip)

# -------------------------
# URL Detector
# -------------------------
elif menu == "🌐 Phishing URL Detector":

    st.title("🌐 AI Phishing URL Detector")

    st.write("Enter a website URL to check whether it is safe or phishing.")

    url = st.text_input("Website URL")

    if st.button("🔍 Scan URL"):

        if url == "":
            st.warning("Please enter a URL.")

        else:

            # Rule Based Analysis
            score, result, reasons = analyze_url(url)

            # ML Prediction
            ml_result, confidence = predict_url(url)

            st.subheader("Rule-Based Analysis")

            st.progress(min(score, 100))

            st.metric("Risk Score", f"{score}%")

            if "Phishing" in result:
                st.error(result)
            else:
                st.success(result)

            if reasons:
                st.subheader("Detected Reasons")
                for reason in reasons:
                    st.write("⚠️", reason)

            st.divider()

            st.subheader("🤖 Machine Learning Prediction")

            if "Safe" in ml_result:
                st.success(ml_result)
            else:
                st.error(ml_result)

            st.metric("Confidence", f"{confidence}%")

# -------------------------
# Email Detector
# -------------------------
elif menu == "📧 Email Detector":

    st.title("📧 AI Email Phishing Detector")

    st.write("Paste the email content below to analyze it.")

    email = st.text_area(
        "Paste Email Here",
        height=250
    )

    if st.button("📩 Analyze Email"):

        if email.strip() == "":
            st.warning("Please paste an email.")
        else:

            score, result, reasons = analyze_email(email)

            st.subheader("Analysis Result")

            st.progress(min(score, 100))

            st.metric("Risk Score", f"{score}%")

            if "Safe" in result:
                st.success(result)
            elif "Suspicious" in result:
                st.warning(result)
            else:
                st.error(result)

            st.subheader("Detected Indicators")

            if reasons:
                for reason in reasons:
                    st.write("⚠️", reason)
            else:
                st.success("No suspicious keywords detected.")

# -------------------------
# AI Chatbot
# -------------------------
elif menu == "🤖 AI Chatbot":

    st.title("🤖 AI Cyber Security Assistant")

    st.write("Ask any Cyber Security related question.")

    question = st.text_area(
        "Your Question",
        height=120
    )

    if st.button("🚀 Ask AI"):

        if question.strip() == "":
            st.warning("Please enter a question.")
        else:

            with st.spinner("AI is thinking..."):

                answer = ask_ai(question)

            st.success("Answer")

            st.write(answer)

# -------------------------
# Dashboard
# -------------------------
elif menu == "📊 Dashboard":

    st.title("📊 Security Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Scans", "0")
    col2.metric("Threats Detected", "0")
    col3.metric("Reports", "0")

    st.info("Dashboard is under development.")# -------------------------