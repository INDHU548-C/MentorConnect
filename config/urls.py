from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('student_login')),
    path('students/', include('students.urls')),
    path('mentors/', include('mentors.urls')),
    path('appointments/', include('appointments.urls')),
]