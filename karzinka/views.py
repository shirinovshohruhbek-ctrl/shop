from django.shortcuts import render, redirect
from django.views import View
from .models import Check, Product, Client
from .forms import ClientForm , ProductForm , CheckForm

class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html',
        )

class CheckView(View):
    def get(self, request):
        checks = Check.objects.all()
        return render(
            request,
            'check/check.html',
            {
                'checks': checks,
            }
        )

class ProductView(View):
    def get(self, request):
        products = Product.objects.all()
        return render(
            request,
            'product/product.html',
            {
                'products': products,
            }
        )
class ClientView(View):
    def get(self, request):
        clients = Client.objects.all()
        return render(
            request,
            'client/client.html',
            {
                'clients': clients,
            }
        )
class CreateClientView(View):
    def get(self, request):
        form = ClientForm()
        return render(
            request,
            'client/create_client.html',
            {
                'form': form,
            }
        )
    def post(self, request):
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('clients')
        return render(
            request,
            'client/create_client.html',
            {
                'form': form,
            }
        )