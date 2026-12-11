from itertools import product

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Check, Product, Client
from .forms import ClientForm, ProductForm, CheckForm


class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html',
        )


# clientlar royxati:
class ClientView(LoginRequiredMixin, View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            clients = Client.objects.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search)
            )
        else:
            clients = Client.objects.all()
        return render(
            request,
            'client/client.html',
            {
                'clients': clients,
                'search': search,
            }
        )


class DetailClientView(View):
    def get(self, request, pk):
        client = Client.objects.get(pk=pk)
        return render(
            request,
            'client/detail_client.html',
            {
                'client': client,
            }
        )


class CreateClientView(LoginRequiredMixin, View):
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


class DeleteClientView(View):
    def get(self, request, pk):
        client = get_object_or_404(Client, pk=pk)
        return render(
            request,
            'client/delete_client.html',
            {
                'client': client,
            }
        )

    def post(self, request, pk):
        client = get_object_or_404(Client, pk=pk)
        client.delete()
        return redirect('clients')

class UpdateClientView(LoginRequiredMixin, View):
    def get(self, request, pk):
        client = get_object_or_404(Client, pk=pk)
        form = ClientForm(instance=client)
        return render(
            request,
            'client/update_client.html',
            {
                'form': form,
                'client': client,
            }
        )
    def post(self, request, pk):
        client = get_object_or_404(Client, pk=pk)
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect('clients')


# productlar royxati:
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


class DetailProductView(View):
    def get(self, request, pk):
        product = Product.objects.get(pk=pk)
        return render(
            request,
            'product/detail_product.html',
            {
                'product': product,
            }
        )


class CreateProductView(LoginRequiredMixin, View):
    def get(self, request):
        form = ProductForm()
        return render(
            request,
            'product/create_product.html',
            {
                'form': form,
            }
        )

    def post(self, request):
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('products')
        return render(
            request,
            'product/create_product.html',
            {
                'form': form,
            }
        )


class DeleteProductView(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        return render(
            request,
            'product/delete_product.html',
            {
                'product': product,
            }
        )

    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return redirect('products')

class UpdateProductView(LoginRequiredMixin, View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        form = ProductForm(instance=product)
        return render(
            request,
            'product/update_product.html',
            {
                'form': form,
                'product': product,
            }
        )
    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('products')
        return render(
            request,
            'product/update_product.html',
            {
                'form': form,
                'product': product,
            }
        )

# cheklar royxati:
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


class DetailCheckView(View):
    def get(self, request, pk):
        check = Check.objects.get(pk=pk)
        return render(
            request,
            'check/detail_check.html',
            {
                'check': check,
            }
        )


class CreateCheckView(LoginRequiredMixin, View):
    def get(self, request):
        form = CheckForm()
        return render(
            request,
            'check/create_check.html',
            {
                'form': form,
            }
        )

    def post(self, request):
        form = CheckForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('checks')
        return render(
            request,
            'check/create_check.html',
            {
                'form': form,
            }
        )


class DeleteCheckView(View):
    def get(self, request, pk):
        check = get_object_or_404(Check, pk=pk)
        return render(
            request,
            'check/delete_check.html',
            {
                'check': check,
            }
        )

    def post(self, request, pk):
        check = get_object_or_404(Check, pk=pk)
        check.delete()
        return redirect('checks')

class UpdateCheckView(LoginRequiredMixin, View):
    def get(self, request, pk):
        check = get_object_or_404(Check, pk=pk)
        form = CheckForm(instance=check)
        return render(
            request,
            'check/update_check.html',
            {
                'form': form,
                'check': check,
            }
        )
    def post(self, request, pk):
        check = get_object_or_404(Check, pk=pk)
        form = CheckForm(request.POST, instance=check)
        if form.is_valid():
            form.save()
            return redirect('checks')