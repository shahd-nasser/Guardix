from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.models import User as AuthUser
from .models import UserProfile
from monitoring.models import ViolationEvent
from django.contrib import messages


def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:

            login(
                request,
                user
            )
            profile = UserProfile.objects.get(
                user=user
)

            if profile.role == 'student':
                return redirect('student_dashboard')

            elif profile.role == 'instructor':
                return redirect('instructor_dashboard')

            return redirect('admin_dashboard')

    return render(
        request,
        'accounts/login.html'
    )

def logout_view(request):

    logout(request)

    return redirect(
        'login'
    )
def register_view(request):

    if request.method == 'POST':

        username = request.POST['username']

        email = request.POST['email']

        password = request.POST['password']

        role = request.POST['role']

        user = AuthUser.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        UserProfile.objects.create(
            user=user,
            role=role
        )
        

        return redirect('login')

    return render(
        request,
        'accounts/register.html'
    )

@login_required
def profile_view(request):

    return render(
        request,
        'accounts/profile.html'
    )
    violations = ViolationEvent.objects.filter(
    student=request.user
).count()
    return render(
    request,
    'accounts/profile.html',
    {
        'violations': violations
    }
)