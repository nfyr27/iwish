from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class CustomUser(AbstractUser):
    pass


class Wish(models.Model):
    name = models.CharField(_("Название"), max_length=100)
    description = models.TextField(_("Описание"))
    link = models.URLField(_("Ссылка"), blank=True)
    image = models.ImageField(_("Изображение"), upload_to="images/", blank=True, null=True)
    user = models.ForeignKey(CustomUser, verbose_name=_("Пользователь"), on_delete=models.CASCADE)

    def __str__(self):
        return self.name


    class Meta:
        verbose_name = "Желание"
        verbose_name_plural = "Желания"


