import pdfplumber

def extract_text(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()

    return text
#Name, Email, Phone Extract
import re
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_email(text):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"
    emails = re.findall(pattern, text)

    return emails[0] if emails else "Not Found"


def extract_phone(text):
    pattern = r"\b\d{10}\b"

    phones = re.findall(pattern, text)

    return phones[0] if phones else "Not Found"

    return phones[0] if phones else "Not Found"
#Skills Extract
skills_list = [
    "Python",
    "Java",
    "Machine Learning",
    "AI",
    "HTML",
    "CSS",
    "SQL"
]

def extract_skills(text):
    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills


education_keywords = [
    "B.Tech",
    "BTech",
    "Bachelor",
    "Intermediate",
    "SSC",
    "10th",
    "12th",
    "Degree",
    "M.Tech",
    "MBA"
]

def extract_education(text):
    education_found = []

    for edu in education_keywords:
        if edu.lower() in text.lower():
            education_found.append(edu)

    return education_found
experience_keywords = [
    "Intern",
    "Internship",
    "Fresher",
    "Experience",
    "Project",
    "Worked",
    "Developer"
]

def extract_experience(text):
    experience_found = []

    for exp in experience_keywords:
        if exp.lower() in text.lower():
            experience_found.append(exp)

    return experience_found
#Streamlit UI Create
import streamlit as st

st.title("AI Resume Parser")
st.subheader("Upload your resume and extract details")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])

if uploaded_file:
    text = extract_text(uploaded_file)

    lines = text.split("\n")

    name = lines[0].strip()

    name = name.title()

    st.write("Name:", name)

    st.write("Email:", extract_email(text))
    st.write("Phone:", extract_phone(text))

    skills = extract_skills(text)

    st.write("Skills:")

    for skill in skills:
        st.success(skill)

    education = extract_education(text)

    st.write("Education:")

    for edu in education:
        st.info(edu)

    experience = extract_experience(text)

    st.write("Experience:")

    for exp in experience:
        st.warning(exp)

    score = 0

    score += len(skills) * 10
    score += len(education) * 10
    score += len(experience) * 10

    if score > 100:
        score = 100

    st.progress(score / 100)

    st.success(f"Resume Score: {score}/100")