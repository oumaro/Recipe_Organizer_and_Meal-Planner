from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.views.generic.base import TemplateView # <-- MUST be imported!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('recipes/', include('recipes.urls')),
    path('', RedirectView.as_view(url='/recipes/', permanent=False)),  # Redirect root to recipes
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    # 🎯 1. Django's built-in authentication URLs (login, logout, password reset, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
    
    # 🎯 2. Custom accounts URLs (for views like signup)
    path('accounts/', include('accounts.urls')),
    
]

