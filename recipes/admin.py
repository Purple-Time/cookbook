from django.contrib import admin
from .models import Recipe, Ingredient, RecipeIngredient, Instruction, IngredientAlias, RecipeVisit

class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient

class RecipeAdmin(admin.ModelAdmin):

    @admin.display(description='Author')
    def author_full_name(self, obj):
        return f"{obj.author.first_name} {obj.author.last_name}"

    list_display = ['title', 'author_full_name']
    search_fields = ['author__first_name', 'author__last_name', 'title', 'description', 'recipeingredient__ingredient__name']
    list_filter = ['author']
    inlines = [RecipeIngredientInline]

admin.site.register(Recipe, RecipeAdmin)
admin.site.register(Ingredient)
admin.site.register(RecipeIngredient)
admin.site.register(Instruction)
admin.site.register(IngredientAlias)
admin.site.register(RecipeVisit)
