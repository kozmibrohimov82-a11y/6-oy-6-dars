from django import forms
from .models import *

class ServiceForm(forms.ModelForm):
    class Meta:
        model=Service
        fields='__all__'

class ServiceCategoryForm(forms.ModelForm):
    class Meta:
        model=ServiceCategory
        fields='__all__'

class MechanicForm(forms.ModelForm):
    class Meta:
        model=Mechanic
        fields='__all__'