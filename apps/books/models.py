from django.db import models

# Create your models here.

class Author(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name}"

class Books(models.Model):
    title = models.CharField(max_length=255)
    about = models.TextField(blank=True, null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books_list')

    def __str__(self):
        return f"{self.title} | {self.author}"