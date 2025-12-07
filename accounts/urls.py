# accounts/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Custom path for user registration
    path('signup/', views.SignUpView.as_view(), name='signup'),
]