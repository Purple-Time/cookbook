from django.db import models


class Recipe(models.Model):
    author = models.ForeignKey(
        'accounts.User',
        on_delete=models.PROTECT
    )
    title = models.CharField(max_length = 50)
    description = models.TextField()
    notes = models.TextField(
        blank = True,
        null = True
    )
    preparation_time = models.DurationField(
        blank = True,
        null = True
    )
    cooking_time = models.DurationField(
        blank = True,
        null = True
    )
    num_servings = models.DecimalField(
        max_digits = 8,
        decimal_places = 3,
        blank = True,
        null = True
    )
    date_added = models.DateTimeField(
        auto_now_add = True
    )
    recipe_photo = models.ImageField(
        upload_to = 'recipe_images/',
        blank = True,
        null = True
    )

    class Meta:
        ordering = ['title']

    def __str__(self) -> str:
        return self.title



class Ingredient(models.Model):
    name = models.CharField(max_length = 100)
    recipes = models.ManyToManyField(
            Recipe,
            through='RecipeIngredient'
    )

    class Meta:
        ordering = ['name']

    def __str__(self) -> str:
        return self.name


class RecipeIngredient(models.Model):
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )
    ingredient = models.ForeignKey(
        Ingredient,
        on_delete=models.PROTECT
    )
    quantity = models.DecimalField(
        max_digits = 8,
        decimal_places = 3
    )
    unit = models.CharField(max_length = 50)

    def __str__(self) -> str:
        if self.quantity <= 1:
            return f"{self.quantity} {self.unit} of {self.ingredient}"
        else:
            return f"{self.quantity} {self.unit}s of {self.ingredient}"

class Instruction(models.Model):

    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )
    instruction_number = models.PositiveIntegerField()

    class Meta:
        ordering = ['instruction_number']


    instruction = models.TextField()

    def __str__(self) -> str:
        return f"Step {self.instruction_number}: {self.instruction[:40]}"

class IngredientAlias(models.Model):
    ingredient = models.ForeignKey(
        Ingredient,
        on_delete=models.PROTECT
    )
    alias = models.CharField(max_length = 150)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['ingredient', 'alias'],
                name='unique_alias'
            )
        ]

    def __str__(self) -> str:
        return self.alias

class RecipeVisit(models.Model):
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        'accounts.User',
        on_delete=models.PROTECT
    )
    view_date = models.DateField(
        auto_now_add = True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['recipe', 'user', 'view_date'],
                name='unique_view_only'
            )
        ]
