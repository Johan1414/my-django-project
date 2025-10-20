from django.urls import path, include
from . import views


urlpatterns = [
    path('', views.user_db_home, name='user_db_home'),
    path('register/', views.user_register, name='user_register'),
    path('profile/', views.user_profile, name='user_profile'),
]