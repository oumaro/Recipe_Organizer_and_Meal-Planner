# planner/urls.py
from django.urls import path
from . import views

# Set an app_name for easy URL reversal (e.g., {% url 'planner:planner_view' %})
app_name = 'planner' 

urlpatterns = [
    # R - Read (List View): The main weekly calendar view
    path('', views.PlannerView.as_view(), name='planner_view'), 
    
    # C - Create: Endpoint to assign a recipe to a specific day/meal slot
    # We will use this in the view logic, likely via an HTTP POST request
    path('add/', views.MealPlanCreateView.as_view(), name='mealplan_create'),
    
    # D - Delete: Endpoint to remove a recipe from a specific day/meal slot
    path('remove/<int:pk>/', views.MealPlanDeleteView.as_view(), name='mealplan_delete'),
]