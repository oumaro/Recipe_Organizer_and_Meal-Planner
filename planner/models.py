from django.db import models
# planner/models.py
from django.db import models
from django.conf import settings
from recipes.models import Recipe # Import the Recipe model

class MealPlan(models.Model):
    # Use TextChoices for clear, consistent, and readable choices
    class DayOfWeek(models.TextChoices):
        MONDAY = 'MON', 'Monday'
        TUESDAY = 'TUE', 'Tuesday'
        WEDNESDAY = 'WED', 'Wednesday'
        THURSDAY = 'THU', 'Thursday'
        FRIDAY = 'FRI', 'Friday'
        SATURDAY = 'SAT', 'Saturday'
        SUNDAY = 'SUN', 'Sunday'

    class MealType(models.TextChoices):
        BREAKFAST = 'B', 'Breakfast'
        LUNCH = 'L', 'Lunch'
        DINNER = 'D', 'Dinner'
        SNACK = 'S', 'Snack'

    # Foreign Key to the user (who created this plan entry)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='meal_plans'
    )
    
    # Foreign Key to the Recipe (the recipe being planned)
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='planned_meals'
    )
    
    day_of_week = models.CharField(
        max_length=3,
        choices=DayOfWeek.choices
    )
    
    meal_type = models.CharField(
        max_length=1,
        choices=MealType.choices
    )

    # Constraint to prevent a user from planning the same meal/day slot twice
    class Meta:
        # Enforces that a user can only have one recipe assigned to a specific day/meal type
        unique_together = ('user', 'day_of_week', 'meal_type')
        ordering = ['day_of_week', 'meal_type']

    def __str__(self):
        return f"{self.user.username}'s {self.get_meal_type_display()} on {self.get_day_of_week_display()}: {self.recipe.name}"
# Create your models here.
