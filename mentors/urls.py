from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='mentor_home'),
    path('login/', views.mentor_login, name='mentor_login'),
    path('logout/', views.mentor_logout, name='mentor_logout'),
    path('profile/', views.mentor_profile, name='mentor_profile'),
]