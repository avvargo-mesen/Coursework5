from rest_framework.serializers import ModelSerializer
from users.models import User

class UserSerializer(ModelSerializer):

    class Meta:
         model = User
         extra_kwargs = {"password": {"write_only": True}}
         fields = "id", "email", "password", "phone", "city", "avatar", "tg_chat_id"

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create(**validated_data)
        user.set_password(password)
        user.save()
        return user