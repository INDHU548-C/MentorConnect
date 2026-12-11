import re

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .models import Mentor
from .forms import MentorLoginForm
from students.models import Student


def normalize_department(department):
    return re.sub(r'[^a-z0-9]', '', department.lower())


def home(request):
    mentors = Mentor.objects.all()
    matching_mentors = Mentor.objects.none()

    if request.user.is_authenticated:
        student = Student.objects.filter(
            email=request.user.email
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
            email = form.cleaned_data['email'].strip()
            password = form.cleaned_data['password']

            mentor = Mentor.objects.filter(
                email__iexact=email
            ).first()

            if not mentor:
                messages.error(request, 'Mentor profile not found.')
            else:
                user = authenticate(
                    request,
                    username=email,
                    password=password
                )

                if user is not None:
                    login(request, user)
                    return redirect('mentor_appointments')
                else:
                    messages.error(request, 'Invalid email or password.')
    else:
        form = MentorLoginForm()

    return render(request, 'mentors/login.html', {
        'form': form
    })


def mentor_logout(request):
    logout(request)
    return redirect('mentor_login')