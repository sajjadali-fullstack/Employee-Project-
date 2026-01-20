from django import forms
from testapp.models import Employee
from django.forms import ModelForm


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

        