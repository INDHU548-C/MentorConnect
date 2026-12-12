import re

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Mentor
from .forms import MentorLoginForm
from students.models import Student


def normalize_department(department):
    return re.sub(
        r'[^a-z0-9]',
        '',
        (department or '').lower()
    )


def home(request):
    mentors = Mentor.objects.all()
    matching_mentors = []

    if request.user.is_authenticated:
        email = request.user.email or request.user.username

        student = Student.objects.filter(
            email__iexact=email
        ).first()

        if student:
            student_department = normalize_department(
                student.department
            )

            matching_mentors = [
                mentor for mentor in mentors
                if normalize_department(mentor.department)
                == student_department
            ]

    if not matching_mentors:
        matching_mentors = mentors

    return render(request, 'mentors/home.html', {
        'mentors': mentors,
        'matching_mentors': matching_mentors
    })


def mentor_login(request):
    if request.method == 'POST':
        form = MentorLoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=email,
                password=password
            )

            if user is not None:
                login(request, user)
                messages.success(
                    request,
                    'Mentor login successful!'
                )
                return redirect('mentor_home')
            else:
                messages.error(
                    request,
                    'Invalid email or password.'
                )
    else:
        form = MentorLoginForm()

    return render(request, 'mentors/login.html', {
        'form': form
    })


def mentor_logout(request):
    logout(request)
    return redirect('mentor_login')


@login_required(login_url='mentor_login')
def mentor_profile(request):
    email = request.user.email or request.user.username

    mentor = Mentor.objects.filter(
        email__iexact=email
    ).first()

    return render(
        request,
        'mentors/profile.html',
        {'mentor': mentor}
    )