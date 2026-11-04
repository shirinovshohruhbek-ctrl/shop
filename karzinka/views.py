from django.shortcuts import render
from django.views import View

class HomeView(View):
    def get(self, request):
        son = 12
        return render(
            request,
            'karzinka/home.html',
            {
                'son': son,
            }
        )