from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from .views import (
    HomeView,
    CheckView, CreateCheckView, DetailCheckView, DeleteCheckView, UpdateCheckView,
    ProductView, CreateProductView, DetailProductView, DeleteProductView,UpdateProductView,
    ClientView, CreateClientView, DetailClientView, DeleteClientView, UpdateClientView
)

urlpatterns = [
    path('login/', LoginView.as_view(template_name='login.html', redirect_authenticated_user=True), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(), name='home'),

    path('client/', ClientView.as_view(), name='clients'),
    path('client/<int:pk>/', DetailClientView.as_view(), name='client_detail'),
    path('client/create', CreateClientView.as_view(), name='create_client'),
    path('client/<int:pk>/delete', DeleteClientView.as_view(), name='delete_client'),
    path('client/<int:pk>/update' , UpdateClientView.as_view(), name='update_client'),

    path('product/', ProductView.as_view(), name='products'),
    path('product/<int:pk>/', DetailProductView.as_view(), name='product_detail'),
    path('product/create', CreateProductView.as_view(), name='create_product'),
    path('product/<int:pk>/delete/', DeleteProductView.as_view(), name='delete_product'),
    path('product/<int:pk>/update/', UpdateProductView.as_view(), name='update_product'),

    path('checks/', CheckView.as_view(), name='checks'),
    path('check/<int:pk>', DetailCheckView.as_view(), name='check_detail'),
    path('check/create', CreateCheckView.as_view(), name='create_check'),
    path('check/delete/<int:pk>', DeleteCheckView.as_view(), name='delete_check'),
    path('check/update/<int:pk>', UpdateCheckView.as_view(), name='update_check'),
]
