from django import forms
from .models import StudentSkill, UserProfile


class StudentSkillForm(forms.ModelForm):

    class Meta:
        model = StudentSkill
        fields = ['name', 'skill', 'category', 'target_skill']


class UserProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile
        fields = ['profile_image']