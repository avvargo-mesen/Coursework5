from rest_framework import serializers
from habits.models import Habit
from habits.validators import RelatedHabitRewardValidator, DurationValidator, RelatedHabitPleasantValidator, \
    RelatedHabitRewardPleasantValidator, PeriodicityValidator


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = "__all__"
        read_only_fields = ("user",)
        validators = [RelatedHabitRewardValidator(), DurationValidator(field="duration"),
                      RelatedHabitPleasantValidator(), RelatedHabitRewardPleasantValidator(),
                      PeriodicityValidator(field="periodicity")]
