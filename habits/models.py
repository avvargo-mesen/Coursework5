from django.db import models
from django.conf import settings

# Create your models here.
class Habit(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    time = models.TimeField(verbose_name="Время")
    place = models.CharField (max_length =255, verbose_name="Место")
    action = models.CharField (max_length =255, verbose_name="Действие")
    is_pleasant = models.BooleanField(default=False)
    related_habit = models.ForeignKey('self', on_delete=models.SET_NULL, blank=True, null=True)
    periodicity = models.PositiveIntegerField(default=1, verbose_name="Переодичность")
    reward = models.CharField (max_length =255, blank=True, null=True, verbose_name="Награда")
    duration = models.PositiveIntegerField(default=60, verbose_name="Продолжительность")
    is_public = models.BooleanField(default=False)

    def __str__(self):
        return self.action

    class Meta:
        verbose_name = 'Привычка'
        verbose_name_plural = 'Привычки'