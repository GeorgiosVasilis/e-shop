from django import forms
from store.models import Product

class LoginForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Name'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))


class RegisterForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Name'}))
    email = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))

class ProductReviewForm(forms.ModelForm):
    class Meta:
        model = Product 
        fields=['reviews']
    # review = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Write your product review here'}))