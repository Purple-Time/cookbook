from django.db import models

class Recipe(models.Model):
    ...





class RECIPES:
    def __init__(self, id: int, author_id: int, title: str, description: str, notes: str) -> None:
        self.id = None
        self.author_id = None
        self.title = None
        self.description = None
        self.notes = None
