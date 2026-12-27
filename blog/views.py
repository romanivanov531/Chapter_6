from django.shortcuts import render
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from blog.models import Publication

# Create your views here.

class PublicationListView(ListView):
    model = Publication

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(publication=True)


class PublicationDetailView(DetailView):
    model = Publication

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        self.object.views_count += 1
        self.object.save()
        return self.object


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['publication_view_count'] = Publication.objects.filter(publication=self.object.publication).count()
        return context


class PublicationCreateView(CreateView):
    model = Publication
    fields = ['title', 'content', 'image', 'publication', 'views_count']
    success_url = reverse_lazy('blog:publications_list/publication.pk')


class PublicationUpdateView(UpdateView):
    model = Publication
    fields = ['title', 'content', 'image', 'publication', 'views_count']
    success_url = reverse_lazy('blog:publications_list')

    def get_success_url(self):
        return reverse('blog:publication_detail', args=[self.kwargs.get('pk')])


class PublicationDeleteView(DeleteView):
    model = Publication
    success_url = reverse_lazy('blog:publications_list')
