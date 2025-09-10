from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/', views.show_books, name="book_list"),
    path('category/', views.show_categories, name = 'category'),
    path('add_book/', views.add_book, name="add_books"),
    path('edit_book/<int:pk>/', views.edit_book, name = "edit_book")
    
]