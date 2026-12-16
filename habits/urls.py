from django.urls import path
from habits.apps import HabitsConfig
from habits.views import HabitListAPIView, HabitCreateAPIView, PublicHabitListAPIView, HabitRetrieveAPIView, \
    HabitUpdateAPIView, HabitDestroyAPIView

app_name = HabitsConfig.name

urlpatterns = [
    path("create/", HabitCreateAPIView.as_view(), name='HabitCreate'),
    path("", HabitListAPIView.as_view(), name='HabitList'),
    path("public/", PublicHabitListAPIView.as_view(), name="PublicHabitList"),
    path("<int:pk>/", HabitRetrieveAPIView.as_view(), name='HabitRetrieve'),
    path("update/<int:pk>/", HabitUpdateAPIView.as_view(), name='HabitUpdate'),
    path("delete/<int:pk>/", HabitDestroyAPIView.as_view(), name='HabitDelete'),
]
