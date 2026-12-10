from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .forms import StudentForm
from .models import Student
from appointments.models import Appointment, MentorProgress


@login_required(login_url='student_login')
def home(request):
    student = Student.objects.filter(
        email=request.user.email
    ).first()

    appointments = []
    progress_records = []

    if student:
        appointments = Appointment.objects.filter(
            student=student
        ).select_related('mentor').order_by('-id')

        progress_records = MentorProgress.objects.filter(
            student=student
        ).select_related('mentor').order_by('-updated_at')

    return render(
        request,
        'students/home.html',
        {
            'appointments': appointments,
            'progress_records': progress_records,
        }
    )


def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        password = request.POST.get('password', '')

        if form.is_valid():
            email = form.cleaned_data['email'].strip().lower()

            if not password:
                messages.error(request, 'Please enter a password.')

            elif User.objects.filter(username__iexact=email).exists():
                messages.error(request, 'This email is already registered.')

            elif Student.objects.filter(email__iexact=email).exists():
                messages.error(
                    request,
                    'A student profile with this email already exists.'
                )

            else:
                new_user = User(username=email, email=email)

                try:
                    validate_password(password, user=new_user)

                    student = form.save(commit=False)
                    student.email = email

                    User.objects.create_user(
                        username=email,
                        email=email,
                        password=password
                    )

                    student.save()

                    messages.success(
                        request,
                        'Registration successful! Please login.'
                    )

                    return redirect('student_login')

                except ValidationError as error:
                    for message in error.messages:
                        messages.error(request, message)

        else:
            messages.error(
                request,
                'Please correct the errors in the registration form.'
            )

    else:
        form = StudentForm()

    return render(
        request,
        'students/register.html',
        {'form': form}
    )


def student_login(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('student_home')

        else:
            messages.error(request, 'Invalid email or password.')

    return render(request, 'students/login.html')


def student_logout(request):
    logout(request)
    return redirect('student_login')