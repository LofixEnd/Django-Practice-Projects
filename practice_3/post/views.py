from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import post
# Create your views here.

class HomePageView(ListView):
    model = post
    template_name = 'home.html'

class PostView(DetailView):
    model = post
    template_name = 'post_detail.html'

class CreatePost(CreateView):
    model = post
    template_name = 'add_post.html'
    fields = '__all__'


class EditPost(UpdateView):
    model = post
    template_name = 'edit_post.html'
    fields = ['title','text']

    
class DeletePost(DeleteView):
    model = post
    template_name = 'delete_post.html'
    success_url = reverse_lazy('home')
