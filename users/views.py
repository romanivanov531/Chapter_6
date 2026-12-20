import os
import secrets
from operator import truediv

from django.core.mail import send_mail
from django.shortcuts import redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView

from config.settings import MAILERS
from users.forms import UserRegisterForm
from users.models import User


# Create your views here.
class RegisterView(CreateView):
    template_name = 'register.html'
    form_class = UserRegisterForm
    success_url = reverse_lazy('catalog:products_list')

    def form_invalid(self, form):
        user = form.save()
        user.is_active = False
        token = secrets.token_hex(16)
        user.token = token
        user.save()
        host = self.request.get_host()
        url = f'http://{host}/users/email_confirm/{token}/'
        send_mail(
            subject='Подтверждение почты',
            message=f'Перейти по ссылке для подтверждения почты {url}',
            from_email= os.getenv('EMAIL_HOST_USER'),
            recipient_list=[user.email]
        )
        return super().form_invalid(form)

def email_verification(request, token):
    user = User.objects.get(token=token)
    user.is_active = True
    return redirect(reverse('users:login'))
