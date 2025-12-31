from django import forms
from django.contrib.auth.forms import AuthenticationForm

class ModernLoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Email",
        widget=forms.TextInput(attrs={
            'class': (
                'block w-full px-0 py-2 text-gray-900 border-0 border-b-2 '
                'border-gray-300 appearance-none focus:outline-none focus:ring-0 '
                'focus:border-gray-900 peer bg-transparent'
            ),
            'placeholder': ' ',
            'id': 'email'
        })
    )
    
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': (
                'block w-full px-0 py-2 text-gray-900 border-0 border-b-2 '
                'border-gray-300 appearance-none focus:outline-none focus:ring-0 '
                'focus:border-gray-900 peer bg-transparent pr-10'
            ),
            'placeholder': ' ',
            'id': 'password'
        })
    )

    remember_me = forms.BooleanField(
        required=False,
        label="Remember me",
        widget=forms.CheckboxInput(attrs={
            'class': (
                'w-4 h-4 border border-gray-300 rounded bg-gray-50 '
                'focus:ring-3 focus:ring-blue-300'
            ),
            'id': 'remember_me'
        })
    )