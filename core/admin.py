
from django.contrib import admin
from .models import Skill, Profile, UserSkill, JobRole, RoleSkill

admin.site.register(Skill)
admin.site.register(Profile)
admin.site.register(UserSkill)
admin.site.register(JobRole)
admin.site.register(RoleSkill)
