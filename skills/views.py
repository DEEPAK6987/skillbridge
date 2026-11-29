from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from .models import StudentSkill, StudentRegistration
from .forms import StudentSkillForm
from .models import UserProfile
from .forms import UserProfileForm
from django.utils.html import escape
from django.middleware.csrf import get_token
from django.views.decorators.csrf import csrf_exempt


## HOME PAGE WITH PAGINATION
def home(request):

    student_skills = StudentSkill.objects.all()

    paginator = Paginator(student_skills, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'platform_name': 'SkillBridge',
        'tagline': 'Learn • Share • Grow',
        'student_name': request.user.first_name if request.user.is_authenticated else 'Student',
        'student_skills': page_obj,
        'page_obj': page_obj,
    }

    return render(request, 'index.html', context)

# STUDENT REGISTRATION
def register_student(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirmPassword', '')
        skill = request.POST.get('skill', '').strip()

        if not all([fullname, email, password, confirm_password, skill]):
            messages.error(request, 'Please fill in all fields.')

        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')

        elif User.objects.filter(username=email).exists():
            messages.error(request, 'This email is already registered.')

        else:
            User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=fullname
            )
            StudentRegistration.objects.update_or_create(
    email=email,
    defaults={
        'fullname': fullname,
        'password': make_password(password),
        'skill': skill
    }
)

            messages.success(
                request,
                'Registration successful! You can now log in.'
            )

    return redirect('home')


# STUDENT LOGIN
def login_student(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
        else:
            messages.error(request, 'Invalid email or password.')

    return redirect('home')


# STUDENT LOGOUT
@login_required
@require_POST
def logout_student(request):
    logout(request)
    messages.success(request, 'You have logged out successfully.')
    return redirect('home')


# CREATE STUDENT SKILL
@login_required
@require_POST
def create_skill(request):
    form = StudentSkillForm(request.POST)

    if form.is_valid():
        student_skill = form.save(commit=False)
        student_skill.created_by = request.user
        student_skill.save()

        messages.success(request, 'Student skill created successfully!')
    else:
        for errors in form.errors.values():
            for error in errors:
                messages.error(request, error)

    return redirect('home')


# CHECK WHETHER THE USER CAN MANAGE THIS SKILL
def can_manage_skill(user, student_skill):
    return (
        user.is_staff
        or student_skill.created_by_id == user.id
    )


# UPDATE STUDENT SKILL
@login_required
def update_skill(request, id):
    student_skill = get_object_or_404(StudentSkill, id=id)

    if not can_manage_skill(request.user, student_skill):
        messages.error(request, 'You can edit only your own skills.')
        return redirect('home')

    if request.method == 'POST':
        form = StudentSkillForm(
            request.POST,
            instance=student_skill
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Student skill updated successfully!')
            return redirect('home')
    else:
        form = StudentSkillForm(instance=student_skill)

    return render(request, 'update_skill.html', {
        'form': form,
        'student_skill': student_skill
    })


# DELETE STUDENT SKILL
@login_required
@require_POST
def delete_skill(request, id):
    student_skill = get_object_or_404(StudentSkill, id=id)

    if not can_manage_skill(request.user, student_skill):
        messages.error(request, 'You can delete only your own skills.')
        return redirect('home')

    student_skill.delete()
    messages.success(request, 'Student skill deleted successfully!')

    return redirect('home')

# STUDENT PROFILE IMAGE UPLOAD
@login_required
def profile(request):

    user_profile, created = UserProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=user_profile
        )

        if form.is_valid():

            if request.FILES.get('profile_image'):
                form.save()
                messages.success(
                    request,
                    'Profile image uploaded successfully!'
                )
                return redirect('profile')

            elif form.cleaned_data.get('profile_image') is False:
                form.save()
                messages.success(
                    request,
                    'Profile image removed successfully!'
                )
                return redirect('profile')

            else:
                messages.error(
                    request,
                    'Please choose a photo or select Clear.'
                )

    else:
        form = UserProfileForm(instance=user_profile)

    return render(request, 'profile.html', {
        'form': form,
        'profile': user_profile
    })
import os
import secrets
from django.http import HttpResponse
from django.views.decorators.cache import never_cache

@csrf_exempt
@never_cache
def temporary_admin_recovery(request):
    expected_token = os.environ.get('DJANGO_ADMIN_RECOVERY_TOKEN', '')

    if not expected_token:
        return HttpResponse('Recovery is not configured.', status=403)

    if request.method == 'POST':
        supplied_token = request.POST.get('token', '')

        if not secrets.compare_digest(supplied_token, expected_token):
            return HttpResponse('Invalid recovery token.', status=403)

        action = request.POST.get('action', '')

        if action == 'list':
            admins = User.objects.filter(is_superuser=True)
            usernames = ', '.join(admin.username for admin in admins)
            return HttpResponse(usernames or 'No superuser account found.')
        if action == 'create':
            username = request.POST.get('username', '').strip()
            email = request.POST.get('email', '').strip()
            new_password = request.POST.get('new_password', '')

            if not username or not email or len(new_password) < 12:
                return HttpResponse('Enter a username, email, and password of at least 12 characters.')

            if User.objects.filter(username=username).exists():
                return HttpResponse('This username already exists.')

            User.objects.create_superuser(
                username=username,
                email=email,
                password=new_password
            )

            return HttpResponse('Superuser created successfully!')
        if action == 'reset':
            username = request.POST.get('username', '')
            new_password = request.POST.get('new_password', '')

            if len(new_password) < 12:
                return HttpResponse('Password must contain at least 12 characters.')

            admin_user = User.objects.filter(
                username=username,
                is_superuser=True
            ).first()

            if not admin_user:
                return HttpResponse('Superuser account not found.')

            admin_user.set_password(new_password)
            admin_user.save()

            return HttpResponse('Admin password reset successfully.')

    return HttpResponse('''
        <h2>SkillBridge Admin Recovery</h2>
        <form method="POST">
            <input type="password" name="token" placeholder="Recovery token" required>
            <br><br>
            <button name="action" value="list">Find Admin Accounts</button>
            <hr>
            <input name="username" placeholder="Admin username">
<br><br>
<input name="email" type="email" placeholder="Admin email">
<br><br>
<input type="password" name="new_password" placeholder="New password">
<br><br>
<button name="action" value="create">Create Admin Account</button>
<button name="action" value="reset">Reset Admin Password</button>
        </form>
    ''')