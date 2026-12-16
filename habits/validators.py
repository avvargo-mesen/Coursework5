from rest_framework.serializers import ValidationError


class RelatedHabitRewardValidator:
    """Исключает одновременный выбор связанной привычки и указания вознаграждения"""

    def __call__(self, value):
        related_habit = value.get("related_habit")
        reward = value.get("reward")
        if related_habit and reward:
            raise ValidationError("Это ошибка: одновременный выбор связанной привычки и указания вознаграждения")


class DurationValidator:
    """Время выполнения не больше 120 секунд"""

    def __init__(self, field):
        self.field = field

    def __call__(self, value):
        duration = value.get(self.field)
        if duration is not None and duration > 120:
            raise ValidationError("Это ошибка: время выполнения не больше 120 секунд")


class RelatedHabitPleasantValidator:
    """Cвязанные привычки это привычки с признаком приятной привычки"""

    def __call__(self, value):
        related_habit = value.get("related_habit")

        if related_habit and not related_habit.is_pleasant:
            raise ValidationError("Это ошибка: cвязанные привычки это привычки с признаком приятной привычки")


class RelatedHabitRewardPleasantValidator:
    """У приятной привычки нет вознаграждения или связанной привычки"""

    def __call__(self, value):
        related_habit = value.get("related_habit")
        is_pleasant = value.get("is_pleasant")
        reward = value.get("reward")
        if is_pleasant and (reward or related_habit):
            raise ValidationError("Это ошибка: у приятной привычки нет вознаграждения или связанной привычки")


class PeriodicityValidator:
    """Нельзя выполнять привычку реже, чем 1 раз в 7 дней"""

    def __init__(self, field):
        self.field = field

    def __call__(self, value):
        periodicity = value.get(self.field)
        if periodicity is not None and (periodicity < 1 or periodicity > 7):
            raise ValidationError("Это ошибка: нельзя выполнять привычку реже, чем 1 раз в 7 дней")
