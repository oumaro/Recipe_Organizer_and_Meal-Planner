# accounts/views.py
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm # Use the built-in form

class SignUpView(CreateView):
    # Use the form provided by Django for creating a new User
    form_class = UserCreationForm
    
    # After successful registration, redirect the user to the login page
    success_url = reverse_lazy('login') 
    
    # The template to render the registration form
    template_name = 'registration/signup.html'