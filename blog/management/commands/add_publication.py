from django.core.management.base import BaseCommand
from django.core.management import call_command
from blog.models import Publication


class Command(BaseCommand):
    help = 'Добавляет тестовую публикацию в БД'

    def handle(self, *args, **options):
        Publication.objects.all().delete()
        call_command('loaddata', 'catalog_fixture.json')
        self.stdout.write(self.style.SUCCESS('Данные "Публикация" успешно загружены из фикстуры'))