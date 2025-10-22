from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
            
    def test_serializer_valid_data(self):
        data = {
            'num1': 10.5,
            'num2': 20.3,
            'operator': '+',
            'result': 30.8
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 20.3)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 30.8)
            
    def test_serializer_invalid_data(self):
        data = {
            'num1': 'abc',
            'num2': 20.3,
            'operator': '+',
            'result': 30.8
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

        data = {
            'num1': 10.5,
            'num2': 20.3,
            'operator': 'verylongoperator',
            'result': 30.8
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operator', serializer.errors)