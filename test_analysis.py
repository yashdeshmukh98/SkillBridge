
from core.analysis import analyze_skill_gap

user_skills = {
    "Python": "Intermediate",
    "SQL": "Beginner",
    "Django": "Beginner"
}

required_skills = [
    {"skill": "Python", "required_level": "Advanced", "importance": 5},
    {"skill": "Django", "required_level": "Intermediate", "importance": 4},
    {"skill": "SQL", "required_level": "Intermediate", "importance": 3},
    {"skill": "HTML", "required_level": "Beginner", "importance": 2}
]

result = analyze_skill_gap(user_skills, required_skills)

print("Overall Match:", result["match_percentage"], "%")

for item in result["skill_results"]:
    print(item)
