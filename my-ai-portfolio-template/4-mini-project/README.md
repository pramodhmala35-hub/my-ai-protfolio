
# 🎓 Course Feedback Summarizer

An AI-powered web application that analyzes student course feedback and automatically generates meaningful summaries for faculty.

Instead of manually reading hundreds of student comments, faculty can upload feedback forms in CSV format and receive an organized AI-generated report containing course strengths, major issues, common themes, and actionable recommendations.

## 🚀 Features

- 📂 Upload student feedback using CSV files.
- 📊 Preview uploaded feedback data.
- 📚 Select and analyze individual courses.
- 🤖 AI-powered feedback analysis using Groq API.
- ✅ Identify course strengths.
- ⚠️ Detect major student issues.
- 📌 Generate theme-wise feedback summaries.
- 💡 Suggest actionable improvements for faculty.
- 📥 Download AI-generated reports.
- ⚡ Simple and user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Groq API | AI-powered summarization |
| Pandas | CSV data processing |
| Python-dotenv | Environment variable management |

## 📁 Project Structure

```text
course_feedback_summarizer/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── course_feedback_dataset.csv
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd course_feedback_summarizer
```

### 3. Create a virtual environment

```bash
python -m venv .groqenv
```

### 4. Activate the environment

Windows:

```bash
.groqenv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure Groq API Key

Create a `.env` file in the project directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Get your API key:

https://console.groq.com/keys

### 7. Run the application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 📊 Input Dataset Format

The application accepts CSV files containing student feedback.

Example:

| feedback_id | course_name | student_comment |
|---|---|---|
| 1 | Python | Teaching is excellent |
| 2 | Python | Need more practical sessions |
| 3 | Java | Faculty explains concepts clearly |
| 4 | Java | Lab facilities need improvement |

The application allows users to select the feedback column and course column.

## 🤖 AI Analysis Output

The application generates five major sections:

### 1. Course Strengths
Identifies positive student feedback, effective teaching methods, and useful learning activities.

### 2. Major Issues
Identifies student complaints, learning difficulties, infrastructure problems, and course-related concerns.

### 3. Theme-Wise Summary
Groups similar feedback into common categories such as:

- Teaching Quality
- Course Content
- Laboratory Facilities
- Assignment Management
- Learning Resources

### 4. Action Points for Faculty
Provides practical recommendations to improve teaching quality and student learning experiences.

### 5. Overall Conclusion
Generates a short summary of student satisfaction and course performance.

## 🔐 Security

- Store API keys in the `.env` file.
- Never upload API keys to GitHub.
- Add `.env` to `.gitignore`.
- Do not expose confidential student information in public repositories.

## 🔮 Future Enhancements

- PDF and Excel feedback uploads.
- Sentiment analysis.
- Interactive analytics dashboard.
- Graphical representation of feedback themes.
- Faculty login and authentication.
- Multiple course comparison.
- Export reports as PDF.
- Semester-wise feedback comparison.

## 🎯 Project Objective

The main objective of this project is to reduce the manual effort required to analyze student feedback and help faculty make data-driven decisions to improve course quality and teaching effectiveness.

## 👨‍💻 Project Information

**Project Name:** Course Feedback Summarizer

**Domain:** Artificial Intelligence / Education Technology

**Framework:** Streamlit

**AI Model:** Groq API – GPT-OSS 120B

**Programming Language:** Python

---

⭐ If you find this project useful, consider giving the repository a star!
