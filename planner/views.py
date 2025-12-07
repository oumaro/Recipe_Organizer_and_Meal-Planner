# planner/views.py
from django.views.generic import TemplateView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import MealPlan
from recipes.models import Recipe # We need this for the form
from django import forms
from django.shortcuts import redirect


class PlannerView(LoginRequiredMixin, TemplateView):
    template_name = 'planner/planner_view.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # 1. Fetch all meal plans for the current logged-in user
        meal_plans = MealPlan.objects.filter(user=user)
        
        # 2. Organize plans into a structure for easy display in the template
        # { 'MON': {'B': None, 'L': <MealPlan object>, 'D': None, ...}, ... }
        weekly_plan = {}
        
        # Initialize the structure for all days and meal types
        for day_code, day_name in MealPlan.DayOfWeek.choices:
            weekly_plan[day_code] = {
                meal_code: None 
                for meal_code, meal_name in MealPlan.MealType.choices
            }

        # Populate the structure with actual plans
        for plan in meal_plans:
            weekly_plan[plan.day_of_week][plan.meal_type] = plan

        context['weekly_plan'] = weekly_plan
        context['days_of_week'] = MealPlan.DayOfWeek.choices
        context['meal_types'] = MealPlan.MealType.choices
        
        # Pass the creation form to the context so we can use it in the template
        context['mealplan_form'] = MealPlanForm() 

        return context
    # A simple ModelForm for creating MealPlan entries
class MealPlanForm(forms.ModelForm):
    class Meta:
        model = MealPlan
        # Fields the user will set via a form dropdown/input
        fields = ['recipe', 'day_of_week', 'meal_type']
        
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        # Limit the 'recipe' choices to only the recipes owned by the current user
        if user:
            self.fields['recipe'].queryset = Recipe.objects.filter(created_by=user)
        # Add a placeholder for the user in case no recipes exist
        elif 'recipe' in self.fields:
             self.fields['recipe'].queryset = Recipe.objects.none()


class MealPlanCreateView(LoginRequiredMixin, CreateView):
    model = MealPlan
    form_class = MealPlanForm
    success_url = reverse_lazy('planner:planner_view')

    def get_form_kwargs(self):
        # Pass the current user to the form initializer
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        # Automatically set the 'user' field to the currently logged-in user
        form.instance.user = self.request.user
        return super().form_valid(form)