from django.urls import path
from .views import (
    HomeView,
    CheckView,
    ProductView,
    ClientView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('client', ClientView.as_view(), name='clients'),
    path('product', ProductView.as_view(), name='products'),
    path('checks', CheckView.as_view(), name='checks'),
]
