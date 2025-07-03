import os
import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage
from dotenv import load_dotenv
from fpdf import FPDF
import base64

load_dotenv()

# Session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# Theme toggle
# dark_mode = st.toggle("🌗 Dark Mode", value=True)
# if dark_mode:
#     st.markdown("""
#         <style>
#             body {background-color: #0e1117; color: white;}
#         </style>
#     """, unsafe_allow_html=True)
# else:
#     st.markdown("""
#         <style>
#             body {background-color: white; color: black;}
#         </style>
#     """, unsafe_allow_html=True)

# Optional Auth
password = st.text_input("🔒 Enter access password", type="password")
if password != os.getenv("APP_PASSWORD"):
    st.warning("Please enter correct password.")
    st.stop()

st.title("📝 AI Productivity Assistant")
st.subheader("🚀 Boost your productivity with GPT")
st.caption("Write → Rephrase → Summarize → Tweet — powered by GPT-3.5 Turbo")

# Input fields
task = st.selectbox("🔥 Select a task", ["Rephrase", "Summarize", "Tweet"])
tone = st.selectbox("🧠 Select tone", ["Friendly", "Formal", "Confident", "Encouraging", "Neutral"])
lang = st.selectbox("🌍 Output Language", ["English", "Spanish", "French", "German", "Hindi"])
text_input = st.text_area("📝 Enter your text")

# Chat model
api_key = os.getenv("OPENAI_API_KEY")
chat = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.5, openai_api_key=api_key)

prompt_map = {
    "Rephrase": "Rephrase the following text in a {tone} tone and translate to {lang}:\n{text}",
    "Summarize": "Summarize this text in a {tone} tone and translate to {lang}:\n{text}",
    "Tweet": "Turn this into a tweet in a {tone} tone and translate to {lang}:\n{text}"
}

if st.button("🚀 Run Assistant"):
    if not text_input.strip():
        st.warning("Please enter some text.")
    else:
        prompt = prompt_map[task].format(tone=tone, text=text_input, lang=lang)
        response = chat([HumanMessage(content=prompt)])

        # Store to history
        st.session_state.history.append((text_input, response.content))

        # Display
        st.subheader("💬 AI Suggestion")
        st.success(response.content)

        # Token estimation
        token_count = len(prompt.split()) + len(response.content.split())
        st.caption(f"Approx. token usage: {token_count} tokens")

        # Download PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        safe_content = response.content.encode("latin-1", "replace").decode("latin-1")
        pdf.multi_cell(0, 10, safe_content)
        pdf_output = f"ai_response.pdf"
        pdf.output(pdf_output)

        with open(pdf_output, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
            href = f'<a href="data:application/octet-stream;base64,{b64}" download="AI_Response.pdf">📄 Download PDF</a>'
            st.markdown(href, unsafe_allow_html=True)

        # Copy to clipboard (browser based)
        st.button("📋 Copy Result", on_click=st.toast, args=("Copied (use browser copy)",))

# Display history
if st.session_state.history:
    st.markdown("---")
    st.subheader("🕘 History")
    for idx, (inp, outp) in enumerate(reversed(st.session_state.history[-3:])):
        st.markdown(f"**Input #{idx+1}:** {inp}")
        st.code(outp)
