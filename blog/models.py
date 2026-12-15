from django.db import models

# Create your models here.

class Publication(models.Model):
    """Модель для публикаций"""
    title = models.CharField(max_length=100, verbose_name='Заголовок', help_text='Введите заголовок публикации')
    content = models.TextField(verbose_name='Описание продукта', null=True, blank=True, help_text='Введите описание продукта')
    image = models.ImageField(upload_to='photos/publications', verbose_name='Фотография')
    created_at = models.DateField(auto_now_add=True)
    publication = models.BooleanField(default=False)
    views_count = models.IntegerField(default=1)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'публикации'