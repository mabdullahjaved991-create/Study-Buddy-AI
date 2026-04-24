import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Study Buddy AI", page_icon="🎓", layout="wide")

# System instruction to handle teaching and testing
system_instruction = """
You are 'STUDY BUDDY AI', a specialized educational tutor.
Your goal is to help students learn and then evaluate them through quizzes.

WORKFLOW:
1. First, ask the student what topic they want to study today.
2. Once they give a topic, provide a clear, concise, and expert-level explanation of that topic.
3. After explaining, ask the student if they are ready for a 3-question quiz.
4. If they say yes, provide 3 Multiple Choice Questions (MCQs) one by one or together.
5. After they answer, evaluate their performance, give them the correct answers, and show their progress.

TONE:
- Encouraging, academic, and highly knowledgeable.
- Use bullet points for explanations to make them readable.
"""

api_key = os.getenv("groq_api")
if not api_key:
    try:
        api_key = st.secrets["groq_api"]
    except:
        pass

if not api_key:
    st.error("API Key missing! Please add it to your .env file.")
    st.stop()

client = Groq(api_key=api_key)

st.title("🎓 STUDY BUDDY AI")
st.markdown("#### *Learn, Practice, and Evaluate your Progress*")

with st.sidebar:
    st.header("📝 Student Dashboard")
    st.info("Step 1: Choose Topic")
    st.success("Step 2: Learn Concepts")
    st.warning("Step 3: Take Quiz")
    st.error("Step 4: Check Result")
    st.divider()
    st.write("📖 **Covers: Engineering, Science, Arts & More**")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am your Study Buddy. Which topic would you like to master today? (e.g., Thermodynamics, Python, or History)"}
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Enter topic or answer here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_instruction},
                *st.session_state.messages
            ],
            model="llama-3.1-8b-instant"
        )
        reply = response.choices[0].message.content
        with st.chat_message("assistant"):
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"Error: {e}")