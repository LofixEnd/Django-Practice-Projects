from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView

# Create your views here.
# def homepage(request):
    # return render(request, 'home.html')

class homepage(TemplateView):
    template_name = 'home.html'

class aboutpage(TemplateView):
    template_name = 'about.html'



