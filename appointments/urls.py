from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_appointment, name='book_appointment'),

    path('mentor/', views.mentor_appointments, name='mentor_appointments'),

    path(
        'update/<int:appointment_id>/<str:status>/',
        views.update_appointment_status,
        name='update_appointment_status'
    ),

    path(
        'progress/',
        views.add_progress,
        name='add_progress'
    )
]