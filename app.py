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

def calculate_score(skills):
    max_skills = 10
    score = (len(skills) / max_skills) * 100
    if score > 100:
        score = 100
    return int(score)

@app.route('/', methods=['GET','POST'])
def index():
    skills = []
    score = 0

    if request.method == 'POST':
        file = request.files['resume']
        text = extract_text(file)
        skills = find_skills(text)
        score = calculate_score(skills)

    return render_template('index.html', skills=skills, score=score)

if __name__ == "__main__":
    app.run(debug=True)