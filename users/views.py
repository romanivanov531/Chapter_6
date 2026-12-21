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

    def form_valid(self, form):
        user = form.save()
        self.email_velcome(user_email=user.email)
        return super().form_valid(form)

    def email_velcome(self, user_email):
        subject = 'Welcome'
        message = ' Some message'
        from_email = 'fomanafanya@yandex.ru'
        recipient_list = [user_email, ]
        send_mail(subject, message, from_email, recipient_list)

