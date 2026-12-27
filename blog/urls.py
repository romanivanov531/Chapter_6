from django.urls import path

from blog.views import PublicationListView, PublicationDeleteView, PublicationUpdateView, PublicationCreateView, \
    PublicationDetailView
from catalog.views import ContactsView

app_name = 'blog'

urlpatterns = [
    path('', PublicationListView.as_view(), name='publications_list'),
    path('publications/<int:pk>/', PublicationDetailView.as_view(), name='publication_detail'),
    path('contacts/', ContactsView.as_view(), name='contacts'),
    path('publications/create/', PublicationCreateView.as_view(), name='publication_create'),
    path('publications/<int:pk>/update/', PublicationUpdateView.as_view(), name='publication_update'),
    path('publications/<int:pk>/delete/', PublicationDeleteView.as_view(), name='publication_delete'),
]