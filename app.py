
import streamlit as st
import os

# Page configuration
st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

# Image paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# Session state
if "processed" not in st.session_state:
    st.session_state.processed = False

if "score" not in st.session_state:
    st.session_state.score = None

if "summary_generated" not in st.session_state:
    st.session_state.summary_generated = False

# App title
st.title("📚 AI StudyMate")
st.caption("Your AI-powered Document Q&A and Learning Companion")

# Sidebar - PDF Upload
with st.sidebar:

    st.image(
        os.path.join(ASSETS_DIR, "girl.png"),
        width=200
    )

    st.header("📂 Upload Study Material")

    uploaded_file = st.file_uploader(
        "Choose your PDF file",
        type=["pdf"]
    )

    if uploaded_file:
        st.success(f"Selected: {uploaded_file.name}")

        if st.button("Process Document"):
            st.session_state.processed = True
            st.success("Demo processing completed!")

    else:
        st.info("Please upload a PDF to begin.")

    if st.session_state.processed:
        st.success("Status: Processed (Demo)")
    else:
        st.warning("Status: Waiting for document")


# Main tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Chat Q&A",
    "📝 Summary",
    "📋 Quiz",
    "📊 Progress"
])


# TAB 1 - Chat Q&A
with tab1:

    st.header("Ask Questions from Your PDF")

    question = st.chat_input(
        "Ask something about your study material..."
    )

    if question:
        st.chat_message("user").write(question)

        with st.chat_message("assistant"):

            if st.session_state.processed:
                st.info(
                    "Demo mode: PDF-based AI answering will be "
                    "connected during backend integration."
                )

                st.write(
                    "Source page: Not available in demo mode."
                )

            else:
                st.warning("Please process a PDF first.")

    st.divider()

    st.subheader("📌 Source Reference")

    st.info(
        "The actual PDF page number will appear here "
        "after backend integration."
    )


# TAB 2 - Summary
with tab2:

    st.image(
        os.path.join(ASSETS_DIR, "books.jpg"),
        caption="Dream Big, Study Smart!",
        width=250
    )

    st.header("Study Notes Summary")

    st.write(
        "Generate a simple summary of your uploaded study material."
    )

    if st.button("✨ Generate Summary"):

        if st.session_state.processed:
            st.session_state.summary_generated = True

        else:
            st.warning(
                "Please upload and process a PDF first."
            )

    if st.session_state.summary_generated:

        st.subheader("Sample Summary")

        st.write(
            "This is placeholder content for the frontend demo. "
            "The actual summary will be generated from your PDF "
            "after backend integration."
        )


# TAB 3 - Quiz
with tab3:

    st.header("Test Your Knowledge")

    st.write("Sample multiple-choice questions")

    questions = [
        {
            "question": "1. What does CPU stand for?",
            "options": [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Control Processing User"
            ],
            "answer": "Central Processing Unit"
        },

        {
            "question": "2. Which language is commonly used for AI?",
            "options": ["HTML", "Python", "CSS", "XML"],
            "answer": "Python"
        },

        {
            "question": "3. What is a PDF?",
            "options": [
                "Portable Document Format",
                "Personal Data File",
                "Program Design File",
                "Printed Document Folder"
            ],
            "answer": "Portable Document Format"
        }
    ]

    with st.form("quiz_form"):

        answers = []

        for q in questions:

            st.write("**" + q["question"] + "**")

            answer = st.radio(
                "Choose your answer:",
                q["options"],
                key=q["question"]
            )

            answers.append(answer)

        submitted = st.form_submit_button("Submit Quiz")

        if submitted:

            score = sum(
                answers[i] == questions[i]["answer"]
                for i in range(len(questions))
            )

            st.session_state.score = score

    if st.session_state.score is not None:

        st.subheader("Your Quiz Result")

        st.metric(
            "Score",
            f"{st.session_state.score}/3"
        )


# TAB 4 - Progress Dashboard
with tab4:

    st.image(
        os.path.join(ASSETS_DIR, "girl.png"),
        caption="Every step moves you towards success!",
        width=250
    )

    st.header("📊 Learning Progress Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Topics Covered", "5")

    with col2:
        st.metric(
            "Quiz Score",
            f"{st.session_state.score}/3"
            if st.session_state.score is not None
            else "Not attempted"
        )

    with col3:
        st.metric("Study Sessions", "3")

    st.divider()

    st.subheader("📚 Topics Covered")

    st.write("1. Introduction to Python")
    st.write("2. Basics of Artificial Intelligence")
    st.write("3. Machine Learning")
    st.write("4. Data Structures")
    st.write("5. Database Management")

    st.subheader("⚠️ Areas to Improve")

    st.write("- Machine Learning")
    st.write("- Database Management")

    st.info(
        "Progress information is sample data for the frontend demo."
    )
