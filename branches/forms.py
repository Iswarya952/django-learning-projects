#from django import forms
from django.forms import ModelForm
from .models import branch
from django import forms

# class signupForm(forms.Form):
#     username = forms.CharField(label="Enter your username", required=False)
#     password = forms.CharField(
#         label="Enter your password",
#         required=False,
#         widget=forms.PasswordInput()
#     )
class signupForm(ModelForm):
    class Meta:
        model=branch
        fields=['name']
class EmailForm(forms.Form):
    subject = forms.CharField(max_length=255, widget=forms.TextInput(attrs={
        'placeholder': 'Enter subject',
        'class': 'form-control'
    }))
    message = forms.CharField(widget=forms.Textarea(attrs={
        'placeholder': 'Enter your message',
        'class': 'form-control',
        'rows': 5
    }))

