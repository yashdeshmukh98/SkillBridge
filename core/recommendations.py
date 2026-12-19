
from .models import JobRole
from .analysis import analyze_user_for_role


def recommend_careers(user):

    roles = JobRole.objects.all()

    recommendations = []

    for role in roles:

        result = analyze_user_for_role(user, role)

        recommendations.append({
            "role": role,
            "match_percentage": result["match_percentage"],
            "skill_results": result["skill_results"]
        })

    recommendations.sort(
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    return recommendations
