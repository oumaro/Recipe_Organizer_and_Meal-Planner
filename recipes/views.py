from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Recipe

class RecipeListView(ListView):
    model = Recipe
    template_name = "recipes/recipe_list.html"
    context_object_name = "recipes"

class RecipeDetailView(DetailView):
    model = Recipe
    template_name = "recipes/recipe_detail.html"
    context_object_name = "recipe"

class RecipeCreateView(CreateView):
    model = Recipe
    fields = ['name', 'ingredients', 'instructions']
    template_name = "recipes/recipe_form.html"
    success_url = reverse_lazy("recipe_list")

class RecipeUpdateView(UpdateView):
    model = Recipe
    fields = ['name', 'ingredients', 'instructions']
    template_name = "recipes/recipe_form.html"
    success_url = reverse_lazy("recipe_list")

class RecipeDeleteView(DeleteView):
    model = Recipe
    template_name = "recipes/recipe_confirm_delete.html"
    success_url = reverse_lazy("recipe_list")
