from django import forms
from Naam.models import model_class

class model_class_form(forms.ModelForm):
    class Meta:
        # my_model = model_class
        model = model_class
        fields = ['name', 'title', 'desc']