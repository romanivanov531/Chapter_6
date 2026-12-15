from django.contrib import admin

from blog.models import Publication


# Register your models here.

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'content', 'image')
    list_filter = ('title',)
    search_fields = ('title', 'content')