
LEVEL_SCORES = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}


def analyze_skill_gap(user_skills, required_skills):

    normalized_user_skills = {
        name.strip().lower(): level.strip().capitalize()
        for name, level in user_skills.items()
    }

    total_weight = 0
    earned_weight = 0
    results = []

    for requirement in required_skills:

        skill = requirement["skill"]
        required_level = requirement["required_level"].strip().capitalize()
        importance = requirement["importance"]

        current_level = normalized_user_skills.get(skill.strip().lower())

        required_score = LEVEL_SCORES[required_level]
        current_score = LEVEL_SCORES.get(current_level, 0)

        skill_match = min(current_score / required_score, 1)

        earned_weight += skill_match * importance
        total_weight += importance

        if current_level is None:
            status = "Missing"
        elif current_score >= required_score:
            status = "Meets requirement"
        else:
            status = "Needs improvement"

        results.append({
            "skill": skill,
            "required": required_level,
            "current": current_level or "Not Available",
            "status": status,
            "match": round(skill_match * 100, 2)
        })

    match_percentage = (earned_weight / total_weight) * 100

    return {
        "match_percentage": round(match_percentage, 2),
        "skill_results": results
    }


def analyze_user_for_role(user, role):

    from .models import UserSkill, RoleSkill

    user_skills = {}

    user_records = UserSkill.objects.filter(user=user).select_related("skill")

    for record in user_records:
        user_skills[record.skill.name] = record.proficiency

    required_skills = []

    role_records = RoleSkill.objects.filter(role=role).select_related("skill")

    for record in role_records:
        required_skills.append({
            "skill": record.skill.name,
            "required_level": record.required_level,
            "importance": record.importance
        })

    if not required_skills:
        return {
            "match_percentage": 0,
            "skill_results": []
        }

    return analyze_skill_gap(user_skills, required_skills)
