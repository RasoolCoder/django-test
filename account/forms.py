from django import forms

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from .models import UserSpecifications




class ViewRegisterUserForm(forms.Form):
    username = forms.CharField(max_length=256, required=False)
    email = forms.EmailField(required=False)
    password1 = forms.CharField(label='password', max_length=256, required=False, widget=forms.PasswordInput())
    password2 = forms.CharField(label='Confirm password', max_length=256, required=False, widget=forms.PasswordInput())

    def clean_email(self):
        email = self.cleaned_data['email']
        user = User.objects.filter(email=email).exists()
        if user:
            raise ValidationError('Email already exists!')
        else:
            return email
        
    def clean(self):
        cd = super().clean()
        p1 = cd.get('password1')
        p2 = cd.get('password2')
        if (p1 and p2) and p1 != p2:
            raise ValidationError('Password does not match!')
        

class ViewLoginUserForm(forms.Form):
    username = forms.CharField(max_length=256, required=False, widget=forms.TextInput())
    password = forms.CharField(max_length=256, required=False, widget=forms.PasswordInput())



class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserSpecifications
        exclude = ('user',)