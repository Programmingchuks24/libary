from django import forms
from .models import *
 

class BookForm(forms.ModelForm):

    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "category", "description", "total_copies", "is_available"]
    
class BorrowerForm(forms.ModelForm):

    class Meta:
        model = Borrower
        fields = ["name", "email", "phone_number"]