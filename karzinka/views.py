from django.shortcuts import render
from django.views import View
from .models import Check, Product, Client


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