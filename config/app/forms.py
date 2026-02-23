from django import forms
from .models import Service, ServiceCategory, Mechanic

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'description', 'category', 'price']

class ServiceCategoryForm(forms.ModelForm):
    class Meta:
        model = ServiceCategory
        fields = ['name', 'description']

class MechanicForm(forms.ModelForm):
    class Meta:
        model = Mechanic
        fields = ['full_name', 'experience_year', 'phone', 'image', 'is_active']