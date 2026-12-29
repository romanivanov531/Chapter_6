from django.db import models
from django.db.models import CASCADE

from config import settings
from users.models import User


# Create your models here.

class Category(models.Model):
    """Модель для категорий"""
    name = models.CharField(max_length=150, verbose_name='Название категории', unique=True,
                            help_text='Введите название категории')
    description = models.TextField(verbose_name='Описание категории', help_text='Введите описание категории')

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'
        ordering = ['name']


class Product(models.Model):
    """Модель для продуктов"""
    name = models.CharField(max_length=150, verbose_name='Название продукта', help_text='Введите название продукта')
    description = models.TextField(verbose_name='Описание продукта', null=True, blank=True,
                                   help_text='Введите описание продукта')
    image = models.ImageField(upload_to='photos/', verbose_name='Фотография')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория', related_name='products')
    price = models.IntegerField(verbose_name='Цена', help_text='Введите цену продукта')
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    publication_status = models.BooleanField(verbose_name='Статус публикации', default=False)
    owner = models.ForeignKey(User, verbose_name='Владелец', help_text='Укажите владельца', blank=True, null=True,
                              on_delete=CASCADE)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'продукт'
        verbose_name_plural = 'продукты'
        ordering = ['name']
        permissions = [
            ('can_unpublish_product', 'Разрешение на удаление любого продукта.'),
            ('can_update__product', 'Разрешение на внесение изменений продукта.'),
        ]
