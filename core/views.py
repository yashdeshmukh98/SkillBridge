
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import JobRole, Skill, UserSkill
from .analysis import analyze_user_for_role
from .models import JobRole, Skill, UserSkill, Profile, RoleSkill
from .recommendations import recommend_careers
from .roadmap import generate_roadmap
from .forms import RegistrationForm
from django.contrib.auth import login

def home(request):
    return render(request, 'core/home.html')


@login_required
def skill_analysis(request):

    roles = JobRole.objects.all()
    result = None
    selected_role = None

    if request.method == "POST":
        role_id = request.POST.get("role")
        selected_role = get_object_or_404(JobRole, id=role_id)

        result = analyze_user_for_role(
            request.user,
            selected_role
        )

    return render(request, "core/skill_analysis.html", {
        "roles": roles,
        "result": result,
        "selected_role": selected_role
    })



@login_required
def skill_management(request):

    if request.method == "POST" and request.POST.get("action") == "delete":

        skill_id = request.POST.get("skill_id")

        UserSkill.objects.filter(
            user=request.user,
            id=skill_id
        ).delete()

        return redirect("skill_management")

    if request.method == "POST":

        skill_id = request.POST.get("skill")
        proficiency = request.POST.get("proficiency")

        skill = get_object_or_404(Skill, id=skill_id)

        valid_levels = dict(UserSkill.LEVEL_CHOICES)

        if proficiency in valid_levels:

            user_skill, created = UserSkill.objects.get_or_create(
                user=request.user,
                skill=skill,
                defaults={"proficiency": proficiency}
            )

            if not created:
                user_skill.proficiency = proficiency
                user_skill.save()

        return redirect("skill_management")

    all_skills = Skill.objects.all().order_by("name")

    user_skills = UserSkill.objects.filter(
        user=request.user
    ).select_related("skill")

    return render(request, "core/skill_management.html", {
        "all_skills": all_skills,
        "user_skills": user_skills
    })


@login_required
def profile_management(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={
            "education": "",
            "college": "",
            "experience": "",
            "graduation_year": 2027
        }
    )

    if request.method == "POST":

        profile.education = request.POST.get("education")
        profile.college = request.POST.get("college")
        profile.experience = request.POST.get("experience")
        profile.graduation_year = request.POST.get("graduation_year")

        profile.save()

        return redirect("profile_management")

    return render(request, "core/profile_management.html", {
        "profile": profile
    })



@login_required
def job_roles(request):

    roles = JobRole.objects.all().prefetch_related(
        "roleskill_set__skill"
    )

    return render(request, "core/job_roles.html", {
        "roles": roles
    })

@login_required
def career_recommendations(request):

    recommendations = recommend_careers(request.user)

    return render(request, "core/career_recommendations.html", {
        "recommendations": recommendations
    })


@login_required
def learning_roadmap(request):

    roles = JobRole.objects.all()
    roadmap = None
    selected_role = None

    if request.method == "POST":

        role_id = request.POST.get("role")
        selected_role = get_object_or_404(JobRole, id=role_id)

        roadmap = generate_roadmap(
            request.user,
            selected_role
        )

    return render(request, "core/learning_roadmap.html", {
        "roles": roles,
        "roadmap": roadmap,
        "selected_role": selected_role
    })


def register(request):

    if request.method == "POST":

        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect("home")

    else:
        form = RegistrationForm()

    return render(request, "core/register.html", {
        "form": form
    })

