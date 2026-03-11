from flask import Flask, render_template, request
import pdfplumber
from skill import skills_list

app = Flask(__name__)

def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text.lower()


def find_skills(text):
    found_skills = []
    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)
    return found_skills


def calculate_score(text, skills):

    # Skills score
    skill_score = min(len(skills) * 5, 40)

    # Experience keywords
    exp_keywords = ["internship", "project", "experience", "developed", "built"]
    exp_score = sum(5 for word in exp_keywords if word in text)
    exp_score = min(exp_score, 30)

    # Education keywords
    edu_keywords = ["b.tech", "bachelor", "degree", "university", "college"]
    edu_score = sum(5 for word in edu_keywords if word in text)
    edu_score = min(edu_score, 20)

    # Formatting score
    format_score = 10 if len(text) > 800 else 5

    total = skill_score + exp_score + edu_score + format_score

    return total, skill_score, exp_score, edu_score, format_score


@app.route('/', methods=['GET','POST'])
def index():

    skills = []
    total = skill_score = exp_score = edu_score = format_score = 0

    if request.method == 'POST':

        if 'resume' not in request.files:
            return "No file uploaded"

        file = request.files['resume']

        if file.filename == '':
            return "No selected file"

        text = extract_text(file)

        skills = find_skills(text)

        total, skill_score, exp_score, edu_score, format_score = calculate_score(text, skills)

    return render_template(
        'index.html',
        skills=skills,
        total_score=total,
        skill_score=skill_score,
        exp_score=exp_score,
        edu_score=edu_score,
        format_score=format_score
    )