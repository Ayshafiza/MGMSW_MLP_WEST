from django import forms
from . models import *
class Serviceform(forms.ModelForm):
    class Meta:
        model=Services
        fields= ['name','description','image','link']

class ServiceImagesForm(forms.ModelForm):
    class Meta:
        model=Serviceimages
        fields='__all__'