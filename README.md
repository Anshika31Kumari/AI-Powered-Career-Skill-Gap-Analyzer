# ✦ SkillNova – AI-Powered Career & Skill Gap Analyzer

SkillNova is a Python-based web application that helps users analyze their resumes and identify skill gaps based on their selected career roles.

Users can upload their resumes in PDF format and select a target job role. The system extracts skills from the resume, compares them with predefined skill requirements for the selected role, calculates a match percentage, and provides learning recommendations for missing skills.

## 🚀 Features

- **Resume Upload:** Upload resumes in PDF format.
- **Resume Parsing:** Extract text from uploaded resumes.
- **Skill Extraction:** Identify technical and professional skills from resume content.
- **Job Role Selection:** Choose from five predefined career roles.
- **Skill Gap Analysis:** Compare extracted resume skills with the selected role's skill requirements.
- **Resume Match Score:** Calculate the percentage of matched skills.
- **Matched Skills:** Display skills that match the selected job role.
- **Missing Skills:** Identify skills that need improvement.
- **Learning Recommendations:** Provide suggestions to help users learn missing skills.
- **User-Friendly Interface:** Simple and interactive web interface.

## 💼 Supported Job Roles

SkillNova currently supports the following job roles:

| Job Role | Example Skills |
|---|---|
| Python Developer | Python, Flask, Django, FastAPI, SQL |
| Java Developer | Java, SQL, MySQL, JavaScript |
| Data Analyst | Python, SQL, Excel, Pandas, Power BI |
| Machine Learning Engineer | Python, Machine Learning, TensorFlow, PyTorch |
| Web Developer | HTML, CSS, JavaScript, React, Node.js |

*Note: These are predefined baseline skill profiles used by SkillNova. Actual job requirements may vary across companies and job descriptions.*

## 🖥️ Application Screenshots

### Homepage – Top Section
![SkillNova Homepage Top](screenshots/homepage-top.png)

### Homepage – Middle Section
![SkillNova Homepage Middle](screenshots/homepage-middle.png)

### Homepage – Features Section
![SkillNova Homepage Features](screenshots/homepage-features.png)

### Homepage – Bottom Section
![SkillNova Homepage Bottom](screenshots/homepage-bottom.png)

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **PDF Processing:** PyMuPDF
- **Skill Extraction:** Python Regex and text processing
- **Data Processing:** Pandas
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
Career_Skill_Gap_Analyzer/
│
├── dataset/
│   └── resume_skills.csv
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── screenshots/
│   ├── homepage-top.png
│   ├── homepage-middle.png
│   ├── homepage-features.png
│   └── homepage-bottom.png
│
├── uploads/
│
├── app.py
├── job_description.py
├── recommendations.py
├── resume_parser.py
├── skill_extraction.py
├── data_analysis.py
├── skill_gap_analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The uploads folder is created automatically by the application when required.*

## ⚙️ Installation and Setup

Follow these steps to run SkillNova locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Anshika31Kumari/AI-Powered-Career-Skill-Gap-Analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Powered-Career-Skill-Gap-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## 🔄 How It Works

1. Open the SkillNova web application.
2. Upload your resume in PDF format.
3. Select your target job role.
4. The system extracts text and identifies skills from your resume.
5. Extracted skills are compared with the predefined skills for the selected role.
6. The system calculates the resume match percentage.
7. View matched skills and missing skills.
8. Get learning recommendations to improve your skill set.

## 🎯 Project Objective

The main objective of SkillNova is to help students and job seekers understand how well their current skills align with a selected career role.

It identifies skill gaps and provides learning suggestions, helping users make informed decisions about their career development.

## 🔮 Future Enhancements

- Support for additional job roles.
- Integration with real-time job descriptions.
- Advanced NLP-based skill extraction.
- Improved personalized learning recommendations.
- Resume improvement suggestions.

## 👩‍💻 Author

**Anshika Kumari**

- GitHub: [Anshika31Kumari](https://github.com/Anshika31Kumari)

---

⭐ If you find this project useful, consider giving it a star on GitHub!