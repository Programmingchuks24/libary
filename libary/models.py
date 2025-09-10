from django.db import models

# Create your models here.

class Category(models.Model):

    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank = True, null = True)

    def __str__(self):
        return self.name    
    

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique = True)
    category = models.ForeignKey(Category, on_delete = models.SET_NULL, null = True, related_name="books")
    description = models.TextField(blank = True, null = True)
    total_copies = models.PositiveIntegerField(default=1)
    is_available = models.BooleanField(default=True)


    def __str__(self):
        return self.title
    

class Borrower(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.name