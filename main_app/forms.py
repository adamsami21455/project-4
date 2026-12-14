from django import forms
from .models import PCBuild, Component

class PCBuildForm(forms.ModelForm):
    class Meta:
        model = PCBuild
        fields = ['name','description','purpose','budget']
        

class ComponentForm(forms.ModelForm):
    
    class Meta:
        model = Component
        fields = ['name', 'category', 'brand', 'price', 'specifications', 'image']