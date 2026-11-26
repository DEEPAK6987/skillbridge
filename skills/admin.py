from django.contrib import admin
from .models import StudentSkill, StudentRegistration, UserProfile


@admin.register(StudentSkill)
class StudentSkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'skill', 'category', 'target_skill')


@admin.register(StudentRegistration)
class StudentRegistrationAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'email', 'skill')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'profile_image')