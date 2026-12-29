from datetime import timedelta
from django import forms
from .models import Recipe, RecipeIngredient, Instruction


class RecipeCreationForm(forms.ModelForm):
    preparation_hours = forms.IntegerField(
        required=False,
        min_value = 0,
        label = "Hours"
    )
    preparation_minutes = forms.IntegerField(
        required=False,
        min_value = 0,
        max_value = 59,
        label = "Minutes"
    )
    preparation_time = forms.DurationField(
            required = False,
            widget = forms.HiddenInput()
        )

    cooking_hours = forms.IntegerField(
        required=False,
        min_value = 0,
        label = "Hours"
    )
    cooking_minutes = forms.IntegerField(
        required=False,
        min_value = 0,
        max_value = 59,
        label = "Minutes"
    )
    cooking_time = forms.DurationField(
            required = False,
            widget = forms.HiddenInput()
        )
    class Meta:
        model = Recipe
        fields = [
            'title',
            'description',
            'notes',
            'recipe_photo',
            'preparation_time',
            'cooking_time',
            'num_servings'
        ]

    def clean(self):
        cleaned_data = super().clean()
        prep_hours = cleaned_data.get('preparation_hours')
        prep_minutes = cleaned_data.get('preparation_minutes')
        cook_hours = cleaned_data.get('cooking_hours')
        cook_minutes = cleaned_data.get('cooking_minutes')
        if prep_hours is not None or prep_minutes is not None:
            cleaned_data['preparation_time'] = timedelta(hours = prep_hours or 0, minutes = prep_minutes or 0)
        else:
            cleaned_data['preparation_time'] = None

        if cook_hours is not None or cook_minutes is not None:
            cleaned_data['cooking_time'] = timedelta(hours = cook_hours or 0, minutes = cook_minutes or 0)
        else:
            cleaned_data['cooking_time'] = None

        return cleaned_data


class IngredientCreationForm(forms.ModelForm):

    ingredient_name = forms.CharField(
        max_length=100,
        required=True
    )

    class Meta:
        model = RecipeIngredient
        fields = [
            'quantity',
            'unit',
        ]
    field_order = ['ingredient_name', 'quantity', 'unit']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            self.fields['ingredient_name'].initial = self.instance.ingredient.name

IngredientFormSet = forms.inlineformset_factory(
    Recipe,
    RecipeIngredient,
    form = IngredientCreationForm,
    extra = 3,
    can_delete = True
)

class InstructionCreationForm(forms.ModelForm):
    class Meta:
        model = Instruction
        fields = [
            'instruction',
        ]

InstructionFormSet = forms.inlineformset_factory(
    Recipe,
    Instruction,
    form = InstructionCreationForm,
    extra = 3,
    can_delete = True
)
