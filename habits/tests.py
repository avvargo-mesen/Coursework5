from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from habits.models import Habit
from users.models import User
from habits.tasks import send_habit_reminders
from unittest.mock import patch
from django.utils import timezone


# Create your tests here.

class HabitTestCase(APITestCase):

    @patch('habits.services.requests.get')
    def test_send_habit_reminders(self, mock_get):
        now = timezone.now()
        user = User.objects.create(email = "test@example.com", tg_chat_id = "123456")
        Habit.objects.create(is_pleasant=False, time = now.time(), user=user,
                             place = "Парк", action = "Прогулка", periodicity = 1, duration = 60)
        send_habit_reminders()
        mock_get.assert_called_once()

