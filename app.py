import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

#load api key from .env file
load_dotenv()

# Set up the Google Gemini API client
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

#konfigurasi halaman
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Assistant")
st.caption("Your AI-powered learning companion.")

if not api_key:
    st.error(
        "Gemiini API key belum ditemukan"
        "Periksa file .enc atau Streamlit Secrets untuk memastikan kunci API telah diatur dengan benar."
    )
    st.stop()

client = genai.Client(api_key=api_key)
MODEL_NAME = "gemini-3.5-flash-lite"

#area materi
st.subheader("Materi Pembelajaran")

material = st.text_area(
    "Masukkan materi pembelajaran Anda di sini:",
    height=250,
    placeholder="Contoh: Jelaskan konsep dasar pemrograman Python." 
)

st.divider()

#pilihan fitur
st.subheader("What would you like to do?")

tab1, tab2, tab3, tab4 = st.tabs([
   "📝 Summarize",
    "💡 Explain",
    "🧠 Generate Quiz",
    "❓ Ask Questions"
])

def ask_gemini(prompt):
    """Send a prompt to the Gemini API and return the response."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )
    return response.text

with tab1:
    st.write("Create a concise summary of your study material.")

    if st.button("Summarize Material", key="summarize"):
        if not material.strip():
            st.warning("Please enter study material before summarizing.")
        else:
            prompt = f"""
            Summarize the following study material.
            Use clear headings and bullet points.
            Keep the important concepts and key information.

            STUDY MATERIAL:
            {material}
            """

            with st.spinner("Creating your summary..."):
                try:
                    st.session_state.summary = ask_gemini(prompt)
                except Exception as error:
                    st.error(f"Something went wrong: {error}")

    if "summary" in st.session_state:
        st.markdown("### Your Summary")
        st.markdown(st.session_state.summary)

with tab2:
    st.write("Understand difficult topics in simpler language.")

    explanation_level = st.selectbox(
        "Choose explanation level:",
        ["Beginner", "High School", "University"]
    )

    if st.button("Explain Material", key="explain"):
        if not material.strip():
            st.warning("Please enter your study material first.")
        else:
            prompt = f"""
            Explain the following study material at a {explanation_level}
            level. Use simple language, examples, and step-by-step
            explanations where helpful. Keep the explanation grounded
            in the provided material.

            STUDY MATERIAL:
            {material}
            """

            with st.spinner("Explaining the material..."):
                try:
                    st.session_state.explanation = ask_gemini(prompt)
                except Exception as error:
                    st.error(f"Something went wrong: {error}")

    if "explanation" in st.session_state:
        st.markdown("### Explanation")
        st.markdown(st.session_state.explanation)

with tab3:
    st.write("Generate practice questions from your study material.")

    number_of_questions = st.slider(
        "Number of questions:",
        min_value=3,
        max_value=10,
        value=5
    )

    if st.button("Generate Quiz", key="quiz"):
        if not material.strip():
            st.warning("Please enter your study material first.")
        else:
            prompt = f"""
            Create {number_of_questions} multiple-choice quiz questions
            based only on the following study material.

            For each question:
            - Provide four answer options (A, B, C, D).
            - Clearly state the correct answer.
            - Give a short explanation for the answer.

            STUDY MATERIAL:
            {material}
            """

            with st.spinner("Generating your quiz..."):
                try:
                    st.session_state.quiz = ask_gemini(prompt)
                except Exception as error:
                    st.error(f"Something went wrong: {error}")

    if "quiz" in st.session_state:
        st.markdown("### Your Practice Quiz")
        st.markdown(st.session_state.quiz)

with tab4:
    st.write("Ask questions about the material you provided.")

    question = st.text_input(
        "Your question:",
        placeholder="What is the main concept of this topic?"
    )

    if st.button("Get Answer", key="ask"):
        if not material.strip():
            st.warning("Please enter your study material first.")
        elif not question.strip():
            st.warning("Please enter a question first.")
        else:
            prompt = f"""
            Answer the user's question using the study material below.

            If the answer is not supported by the material, say so
            clearly. Do not invent information.

            STUDY MATERIAL:
            {material}

            USER QUESTION:
            {question}
            """

            with st.spinner("Finding your answer..."):
                try:
                    st.session_state.answer = ask_gemini(prompt)
                except Exception as error:
                    st.error(f"Something went wrong: {error}")

    if "answer" in st.session_state:
        st.markdown("### Answer")
        st.markdown(st.session_state.answer)

st.divider()
st.caption("Built with Python, Streamlit, and Google Gemini.")
            
        