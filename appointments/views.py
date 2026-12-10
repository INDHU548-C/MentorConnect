from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from students.models import Student
from mentors.models import Mentor
from .models import Appointment, MentorProgress
from .forms import AppointmentForm, MentorProgressForm


@login_required(login_url='student_login')
def book_appointment(request):
    student = Student.objects.filter(
        email=request.user.email
    ).first()

    if not student:
        messages.error(request, "Student profile not found.")
        return redirect('student_home')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.student = student
            appointment.save()

            messages.success(
                request,
                "Appointment booked successfully!"
            )
            return redirect('student_home')
    else:
        form = AppointmentForm()

    return render(
        request,
        'appointments/book.html',
        {'form': form}
    )


@login_required(login_url='mentor_login')
def mentor_appointments(request):
    mentor = Mentor.objects.filter(
        email__iexact=request.user.username
    ).first()

    if not mentor:
        mentor = Mentor.objects.filter(
            email__iexact=request.user.email
        ).first()

    if not mentor:
        messages.error(request, "Mentor profile not found.")
        return redirect('mentor_login')

    appointments = Appointment.objects.filter(
        mentor=mentor
    ).select_related('student', 'mentor')

    return render(
        request,
        'appointments/mentor_appointments.html',
        {'appointments': appointments}
    )


@login_required(login_url='mentor_login')
def update_appointment_status(request, appointment_id, status):
    mentor = Mentor.objects.filter(
        email__iexact=request.user.username
    ).first()

    if not mentor:
        mentor = Mentor.objects.filter(
            email__iexact=request.user.email
        ).first()

    if not mentor:
        return redirect('mentor_login')

    if request.method == 'POST' and status in ['Accepted', 'Rejected']:
        appointment = get_object_or_404(
            Appointment,
            id=appointment_id,
            mentor=mentor
        )

        appointment.status = status
        appointment.save()

        messages.success(
            request,
            f"Appointment {status}!"
        )

    return redirect('mentor_appointments')


@login_required(login_url='mentor_login')
def add_progress(request):
    mentor = Mentor.objects.filter(
        email__iexact=request.user.username
    ).first()

    if not mentor:
        mentor = Mentor.objects.filter(
            email__iexact=request.user.email
        ).first()

    if not mentor:
        messages.error(request, "Mentor profile not found.")
        return redirect('mentor_login')

    student_ids = list(
        Appointment.objects.filter(
            mentor=mentor
        ).values_list('student_id', flat=True).distinct()
    )

    if request.method == 'POST':
        form = MentorProgressForm(request.POST)
    else:
        form = MentorProgressForm()

    form.fields['student'].queryset = Student.objects.filter(
        id__in=student_ids
    )

    form.fields['mentor'].queryset = Mentor.objects.filter(
        id=mentor.id
    )

    form.fields['mentor'].initial = mentor

    if request.method == 'POST' and form.is_valid():
        progress = form.save(commit=False)
        progress.mentor = mentor

        if progress.student_id not in student_ids:
            messages.error(
                request,
                "You can only update progress for your own students."
            )
        else:
            progress.save()
            messages.success(
                request,
                "Student progress saved successfully!"
            )
            return redirect('add_progress')

    progress_records = MentorProgress.objects.filter(
        mentor=mentor
    ).select_related('student').order_by('-updated_at')

    return render(
        request,
        'appointments/add_progress.html',
        {
            'form': form,
            'progress_records': progress_records
        }
    )