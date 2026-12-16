from celery import shared_task
from django.utils import timezone
from habits.models import Habit
from habits.services import send_telegram_message


@shared_task
def send_habit_reminders():
    now = timezone.now()
    habits = Habit.objects.filter(is_pleasant=False, time__hour=now.hour, time__minute=now.minute,
                                  user__tg_chat_id__isnull=False)
    for habit in habits:
        habit_time = habit.time
        habit_place = habit.place
        habit_action = habit.action
        send_telegram_message(habit.user.tg_chat_id, f"Начинай {habit_action} в {habit_place} в {habit_time}")
