from django import forms
from app.models import *

class Deptform(forms.Form):
    Deptno = forms.IntegerField()
    Dname = forms.CharField()
    Loc = forms.CharField()

class DeptMobelForms(forms.ModelForm):
    class Meta:
        model = Dept 
        fields='__all__'
