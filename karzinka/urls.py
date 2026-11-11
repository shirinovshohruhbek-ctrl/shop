from django.urls import path
from .views import (
    HomeView,
    CheckView,
    ProductView,
    ClientView, CreateClientView ,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('client', ClientView.as_view(), name='clients'),
    path('client/create', CreateClientView.as_view(), name='create_client'),
    path('product', ProductView.as_view(), name='products'),
    path('checks', CheckView.as_view(), name='checks'),
]
