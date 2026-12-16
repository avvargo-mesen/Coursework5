from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from users.models import User

# Create your tests here.

class UserTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create(email='test@example.com')
        self.user.set_password('12345')
        self.user.save()

    def test_user_register(self):
        url = reverse('users:register')
        data = {"email": "test2@example.com", "password":"123456"}

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 2)


    def test_user_login(self):
        url = reverse('users:token_obtain_pair')
        data = {"email": "test@example.com", "password":"12345"}

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
