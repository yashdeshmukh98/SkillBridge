
from .models import RoleSkill, UserSkill


LEVEL_SCORES = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}


def generate_roadmap(user, role):

    roadmap = []

    user_skills = UserSkill.objects.filter(
        user=user
    ).select_related("skill")

    user_skill_levels = {
        item.skill.id: item.proficiency
        for item in user_skills
    }

    requirements = RoleSkill.objects.filter(
        role=role
    ).select_related("skill")

    for item in requirements:

        current_level = user_skill_levels.get(item.skill.id)

        if current_level:
            current_level = current_level.strip().capitalize()
        required_level = item.required_level.strip().capitalize()

        current_score = LEVEL_SCORES.get(current_level, 0)
        required_score = LEVEL_SCORES.get(required_level, 0)

        if current_score < required_score:

            roadmap.append({
                "skill": item.skill.name,
                "current_level": current_level or "Not Available",
                "target_level": required_level,
                "importance": item.importance
            })

    roadmap.sort(
        key=lambda x: x["importance"],
        reverse=True
    )

    return roadmap
