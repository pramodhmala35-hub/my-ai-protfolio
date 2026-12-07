
import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# Page configuration
st.set_page_config(
    page_title="Course Feedback Summarizer",
    page_icon="🎓",
    layout="wide"
)

# Application heading
st.title("🎓 Course Feedback Summarizer")
st.markdown(
    "### AI-Based Student Feedback Analysis System"
)
st.write(
    "Upload student feedback and generate AI-powered "
    "strengths, issues, themes and action points."
)

st.divider()

# File uploader
st.subheader("📁 Upload Student Feedback CSV")

uploaded_file = st.file_uploader(
    "Choose your feedback CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("CSV file is empty.")
            st.stop()

        st.success("File uploaded successfully!")

        st.subheader("📊 Uploaded Feedback Data")
        st.dataframe(df, use_container_width=True)

        # Select feedback column
        feedback_columns = [
            col for col in df.columns
            if any(word in col.lower() for word in
                   ["comment", "feedback", "review", "response"])
        ]

        if not feedback_columns:
            st.warning(
                "No feedback column detected. "
                "Please check your CSV column names."
            )
            feedback_column = st.selectbox(
                "Select feedback column",
                df.columns
            )
        else:
            feedback_column = st.selectbox(
                "Select feedback column",
                feedback_columns
            )

        # Course selection
        course_columns = [
            col for col in df.columns
            if any(word in col.lower() for word in
                   ["course", "subject", "class"])
        ]

        selected_df = df.copy()

        if course_columns:
            course_column = st.selectbox(
                "Select course column",
                course_columns
            )

            courses = (
                df[course_column]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_course = st.selectbox(
                "Choose course",
                ["All Courses"] + sorted(courses)
            )

            if selected_course != "All Courses":
                selected_df = df[
                    df[course_column].astype(str) == selected_course
                ]

        # Clean feedback
        comments = (
            selected_df[feedback_column]
            .dropna()
            .astype(str)
            .str.strip()
        )

        comments = comments[comments != ""]

        st.metric("Total Student Feedback", len(comments))

        st.divider()

        # Generate AI analysis
        if st.button(
            "🚀 Generate AI Analysis",
            type="primary",
            use_container_width=True
        ):

            if not API_KEY:
                st.error(
                    "Groq API key not found. "
                    "Please add GROQ_API_KEY in your .env file."
                )

            elif comments.empty:
                st.error("No valid feedback comments found.")

            else:

                try:
                    client = Groq(api_key=API_KEY)

                    # Limit input size
                    feedback_text = "\n".join(
                        f"- {comment}"
                        for comment in comments.tolist()[:200]
                    )

                    prompt = f"""
                    Analyze these student course feedback comments.

                    STUDENT FEEDBACK:
                    {feedback_text}

                    Generate a professional report with:

                    1. COURSE STRENGTHS
                    Identify positive feedback and teaching strengths.

                    2. MAJOR ISSUES
                    Identify student complaints and problems.

                    3. THEME-WISE SUMMARY
                    Group similar feedback into common themes.

                    4. ACTION POINTS FOR FACULTY
                    Suggest practical improvements for teachers.

                    5. OVERALL CONCLUSION
                    Give a short course satisfaction summary.

                    IMPORTANT:
                    - Use simple English.
                    - Do not invent statistics.
                    - Identify repeated themes.
                    - Give practical recommendations.
                    - Use only the provided feedback.
                    """

                    with st.spinner(
                        "AI is analyzing student feedback..."
                    ):

                        response = client.chat.completions.create(
                            model="openai/gpt-oss-120b",
                            messages=[
                                {
                                    "role": "system",
                                    "content": (
                                        "You are an expert educational "
                                        "feedback analyst."
                                    )
                                },
                                {
                                    "role": "user",
                                    "content": prompt
                                }
                            ],
                            temperature=0.3,
                            max_tokens=2500
                        )

                    summary = response.choices[0].message.content

                    if not summary:
                        st.error("AI returned an empty response.")

                    else:
                        st.session_state["summary"] = summary

                except Exception as e:
                    st.error(f"AI Error: {e}")

        # Display analysis
        if "summary" in st.session_state:

            st.divider()

            st.subheader("📋 AI Generated Feedback Summary")

            st.markdown(st.session_state["summary"])

            st.download_button(
                "⬇️ Download AI Summary",
                data=st.session_state["summary"],
                file_name="course_feedback_summary.txt",
                mime="text/plain"
            )

    except Exception as e:
        st.error(f"File processing error: {e}")

else:
    st.info(
        "Please upload a CSV file to start analyzing student feedback."
    )

    st.markdown("""
    ### Features

    - Upload student feedback CSV
    - View uploaded feedback
    - Select individual courses
    - Generate AI analysis using Groq
    - Identify course strengths
    - Find common student issues
    - Generate faculty action points
    - Download AI report
    """)
