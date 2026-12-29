from django.shortcuts import render, get_object_or_404, redirect
from .models import Recipe, RecipeVisit, Ingredient, Instruction
from django.utils import timezone
from django.db.models import Q, Count, Max
from accounts.models import User
from django.db import transaction
from .forms import RecipeCreationForm, IngredientCreationForm, IngredientFormSet, InstructionCreationForm, InstructionFormSet


def home(request):

    #most recently added recipe
    recent_recipe = Recipe.objects.order_by('-date_added').first()

    #most viewed recipe today
    most_viewed_recipes = Recipe.objects.filter(
        recipevisit__view_date = timezone.localdate()
    ).annotate(
        view_count = Count('recipevisit')
    )

    highest_count = most_viewed_recipes.aggregate(
        highest = Max('view_count')
    )['highest']

    most_viewed_recipe = most_viewed_recipes.filter(
        view_count = highest_count
    ).order_by('?').first()

    #random recipe
    random_recipe = Recipe.objects.order_by('?').first()

    return render(
        request,
        'recipes/home.html',
        {
            'recent_recipe': recent_recipe,
            'most_viewed_recipe': most_viewed_recipe,
            'random_recipe': random_recipe
        }
    )

def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    RecipeVisit.objects.get_or_create(
            recipe = recipe,
            user = request.user,
            view_date = timezone.localdate()
        )

    return render(
        request,
        'recipes/recipe_detail.html',
        {'recipe': recipe}
    )

def recipe_list(request):

    # search and sort default
    search_query = request.GET.get('search', '')
    sort_by = request.GET.get('sort', 'alphabetical')
    author_id = request.GET.get('author', '')

    recipes = Recipe.objects.all()

    # search title and author name
    if search_query:
        recipes = recipes.filter(
            Q(title__icontains = search_query) |
            Q(author__first_name__icontains = search_query) |
            Q(author__last_name__icontains = search_query)
        )

    # author filter
    if author_id:
        recipes = recipes.filter(
            author_id = author_id
        )

    # sort results
    if sort_by == 'alphabetical':
        recipes = recipes.order_by(
            'title'
        )
    if sort_by == 'alphabetical_desc':
        recipes = recipes.order_by(
            '-title'
        )
    if sort_by == 'newest':
        recipes = recipes.order_by(
            '-date_added'
        )
    if sort_by == 'oldest':
        recipes = recipes.order_by(
            'date_added'
        )

    # users recipes sort
    contributors = User.objects.filter(
        recipe__isnull = False
    ).distinct().order_by('last_name', 'first_name')

    # render
    return render(
        request,
        'recipes/recipe_list.html',
        {
            'recipes': recipes,
            'contributors': contributors,
            'search_query': search_query,
            'selected_author': author_id,
            'sort_by': sort_by,
        }
    )

def test_design(request):

    return render(
        request,
        'recipes/test_design.html',
    )


def create_recipe(request):
    if request.method == 'POST':
        recipe_form = RecipeCreationForm(request.POST, request.FILES)
        ingredient_formset = IngredientFormSet(request.POST, instance = recipe_form.instance, prefix = 'ingredients')
        instruction_formset = InstructionFormSet(request.POST, instance = recipe_form.instance, prefix = 'instructions')

        recipe_valid = recipe_form.is_valid()
        ingredients_valid = ingredient_formset.is_valid()
        instructions_valid = instruction_formset.is_valid()
        if recipe_valid and ingredients_valid and instructions_valid:
            with transaction.atomic():
                recipe = recipe_form.save(commit = False)
                recipe.author = request.user
                recipe.save()
                for form in ingredient_formset.forms:
                    if not form.has_changed():
                        continue
                    if form.cleaned_data.get('DELETE'):
                        continue
                    ingredient_name = form.cleaned_data['ingredient_name'].strip()
                    ingredient = Ingredient.objects.filter(name__iexact=ingredient_name).first()
                    if ingredient is None:
                        ingredient = Ingredient.objects.create(name=ingredient_name)
                    recipe_ingredient = form.save(commit = False)
                    recipe_ingredient.ingredient = ingredient
                    recipe_ingredient.recipe = recipe
                    recipe_ingredient.save()
                instruction_formset.instance = recipe
                instructions = instruction_formset.save(commit = False)
                for instruction in instruction_formset.deleted_objects:
                    instruction.delete()
                for number, instruction in enumerate(instructions, start = 1):
                    instruction.instruction_number = number
                    instruction.save()
            return redirect('recipe_detail', recipe_id=recipe.id)

    else:
        recipe_form = RecipeCreationForm()
        ingredient_formset = IngredientFormSet(instance = recipe_form.instance, prefix = 'ingredients')
        instruction_formset = InstructionFormSet(instance = recipe_form.instance, prefix = 'instructions')

    return render(request, 'recipes/create_recipe.html', {
        'recipe_form': recipe_form,
        'ingredient_formset': ingredient_formset,
        'instruction_formset': instruction_formset,
    }
    )

def profile_page(request):

    return render(
        request,
        'recipes/profile_page.html',
    )

def edit_recipe(request, recipe_id):
    recipe = get_object_or_404(Recipe, pk = recipe_id)

    if recipe.author != request.user:
        # deny access add error later
        return redirect('recipe_detail', recipe_id=recipe.id)

    if request.method == 'POST':
        recipe_form = RecipeCreationForm(
            request.POST, request.FILES, instance=recipe,
        )
        ingredient_formset = IngredientFormSet(
            request.POST, instance=recipe, prefix = 'ingredients'
        )
        instruction_formset = InstructionFormSet(
            request.POST, instance=recipe, prefix = 'instructions'
        )

        recipe_valid = recipe_form.is_valid()
        ingredients_valid = ingredient_formset.is_valid()
        instructions_valid = instruction_formset.is_valid()

        if recipe_valid and ingredients_valid and instructions_valid:
            with transaction.atomic():
                recipe_form.save()
                ingredient_formset.save(commit=False)
                for ingredient in ingredient_formset.deleted_objects:
                    ingredient.delete()
                for form in ingredient_formset.forms:
                    if not form.has_changed():
                        continue
                    if form.cleaned_data.get('DELETE'):
                        continue
                    ingredient_name = form.cleaned_data['ingredient_name'].strip()
                    ingredient = Ingredient.objects.filter(name__iexact=ingredient_name).first()
                    if ingredient is None:
                        ingredient = Ingredient.objects.create(name=ingredient_name)
                    recipe_ingredient = form.save(commit = False)
                    recipe_ingredient.ingredient = ingredient
                    recipe_ingredient.recipe = recipe
                    recipe_ingredient.save()

                instruction_formset.save(commit = False)

                for instruction in instruction_formset.deleted_objects:
                    instruction.delete()

                number = 1
                for form in instruction_formset.forms:
                    if form.cleaned_data.get('DELETE'):
                        continue

                    if not form.has_changed() and not form.instance.pk:
                        continue

                    instruction = form.save(commit = False)
                    instruction.instruction_number = number
                    instruction.save()

                    number += 1

            return redirect('recipe_detail', recipe_id = recipe.id)
    else:
        recipe_form = RecipeCreationForm(instance = recipe)
        ingredient_formset = IngredientFormSet(instance = recipe, prefix = 'ingredients')
        instruction_formset = InstructionFormSet(instance = recipe, prefix = 'instructions')

    return render(request, 'recipes/edit_recipe.html', {
        'recipe_form': recipe_form,
        'ingredient_formset': ingredient_formset,
        'instruction_formset': instruction_formset,
    }
    )
