
from django.db import models
from django.conf import settings


class StudentSkill(models.Model):
    name = models.CharField(max_length=100)
    skill = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    target_skill = models.CharField(max_length=100)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='student_skills'
    )

    def __str__(self):
        return self.name


class StudentRegistration(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    skill = models.CharField(max_length=100)

    def __str__(self):
        return self.fullname


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username
