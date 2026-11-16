
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('shohruh/', admin.site.urls),
    path('', include('karzinka.urls')),
]
