from .models import Registration
from django.forms import ModelForm, TextInput, PasswordInput, EmailInput


class RegistrationForm(ModelForm):
    class Meta:
        model=Registration
        fields=['name','password','repeat_password','email']

        widgets={
            'name':TextInput(attrs={
                'class':'group',
                'type':'text',
                
            }),
             'password':PasswordInput(attrs={
                'class':'group',
                'type':'password'  
            }),
            'repeat_password':PasswordInput(attrs={
                'class':'group',
                'type':'password'  
            }),
            'email':EmailInput(attrs={
                'class':'group',
                'type':'email'  
            }),
        }