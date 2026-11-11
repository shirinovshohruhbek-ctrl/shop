from django import forms
from .models import Check , Product , Client

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client

        fields =('username','first_name' , 'last_name', 'email', 'phone')


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product

        fields =('quality','name' , 'price', 'quantity', 'description')


class CheckForm(forms.ModelForm):
    class Meta:
        model = Check

        fields =('client','product')
