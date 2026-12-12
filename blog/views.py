from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from blog.models import Publication

# Create your views here.

class PublicationListView(ListView):
    model = Publication


class PublicationDetailView(DetailView):
    model = Publication


class PublicationCreateView(CreateView):
    model = Publication
    fields = ['title', 'content', 'image', 'publication', 'views_count']
    success_url = reverse_lazy('blog:publications_list')


class PublicationUpdateView(UpdateView):
    model = Publication
    fields = ['title', 'content', 'image', 'publication', 'views_count']
    success_url = reverse_lazy('blog:publications_list')


class PublicationDeleteView(DeleteView):
    model = Publication
    success_url = reverse_lazy('blog:publications_list')
