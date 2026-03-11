skills_list = [
"python","java","c","c++","sql",
"machine learning","data analysis",
"html","css","javascript",
"react","node","flask","django",
"tensorflow","pandas","numpy"
]
skills_list = [
    "python","java","c","c++","javascript",
    "html","css","sql","machine learning",
    "data structures","react","flask"
]

experience_keywords = [
    "project","internship","experience",
    "developed","built","implemented"
]

education_keywords = [
    "bachelor","b.tech","bsc","msc",
    "university","college","degree"
]


def calculate_score(text):

    text = text.lower()

    # Skills score
    skills_found = [s for s in skills_list if s in text]
    skills_score = min(len(skills_found) * 5, 40)

    # Experience score
    exp_found = [e for e in experience_keywords if e in text]
    exp_score = min(len(exp_found) * 5, 30)

    # Education score
    edu_found = [e for e in education_keywords if e in text]
    edu_score = min(len(edu_found) * 5, 20)

    # Formatting score (simple length check)
    if len(text) > 800:
        format_score = 10
    else:
        format_score = 5

    total_score = skills_score + exp_score + edu_score + format_score

    return total_score, skills_score, exp_score, edu_score, format_score