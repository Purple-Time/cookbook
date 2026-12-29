from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('recipes/<int:recipe_id>/', views.recipe_detail, name = 'recipe_detail'),
    path('recipes/', views.recipe_list, name = 'recipe_list'),
    path('design_test/', views.test_design, name = 'test_design'),
    path('recipes/new/', views.create_recipe, name = 'create_recipe'),
    path('profile/', views.profile_page, name = 'profile_page'),
    path('recipes/<int:recipe_id>/edit/', views.edit_recipe, name='edit_recipe'),
]
