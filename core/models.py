from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    telefon_raqami = models.CharField(max_length=13)
    tugilgan_sana = models.DateField()


class Retsept(models.Model):
    class QiyinchilikChoice(models.TextChoices):
        OSON = "Oson" , "oson"
        ORTA = "Orta" , "orta"
        QIYIN = 'Qiyin' , "qiyin"

    sarlavha = models.CharField( max_length=50)
    masalliqlar = models.TextField()
    pishirish_vaqti = models.SmallIntegerField()
    qiyinlik_darajasi = models.CharField(choices=QiyinchilikChoice)
    egasi = models.ForeignKey(CustomUser , on_delete=models.CASCADE)
