from django.contrib import admin
from django.urls import path
from skills import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),

    # Home page
    path('', views.home, name='home'),

    # Student Registration
    path('register/', views.register_student, name='register'),

    # Student Login and Logout
    path('login/', views.login_student, name='login'),
    path('logout/', views.logout_student, name='logout'),

    # CREATE - Add Student Skill
    path('skills/create/', views.create_skill, name='create_skill'),

    # UPDATE - Edit Student Skill
    path('skills/update/<int:id>/', views.update_skill, name='update_skill'),

    # DELETE - Delete Student Skill
    path('skills/delete/<int:id>/', views.delete_skill, name='delete_skill'),
    path('profile/', views.profile, name='profile'),
    path(
    'temporary-admin-recovery/',
    views.temporary_admin_recovery,
    name='temporary_admin_recovery'
),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )