from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')
            
    def test_get_endpoint(self):
        Calculation.objects.create(num1=1.0, num2=2.0, operator='+', result=3.0)
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('current_result', response.data)
        self.assertIn('recent_calculations', response.data)
        self.assertEqual(len(response.data['recent_calculations']), 1)

    def test_post_endpoint_add_positive(self):
        data = {'operation': 'add', 'num1': 10.5, 'num2': 20.3}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 30.8)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 20.3)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 30.8)

    def test_post_endpoint_add_negative(self):
        data = {'operation': 'add', 'num1': 5.7, 'num2': -15.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -9.5)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 5.7)
        self.assertEqual(calculation.num2, -15.2)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, -9.5)

    def test_post_endpoint_add_invalid_operand(self):
        data = {'operation': 'add', 'num1': 'abc', 'num2': 10.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_add_missing_operand(self):
        data = {'operation': 'add', 'num1': 5.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_subtract_positive(self):
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 3.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.3)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 3.2)
        self.assertEqual(calculation.operator, '-')
        self.assertEqual(calculation.result, 7.3)

    def test_post_endpoint_subtract_negative(self):
        data = {'operation': 'subtract', 'num1': 3.2, 'num2': 10.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -7.3)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 3.2)
        self.assertEqual(calculation.num2, 10.5)
        self.assertEqual(calculation.operator, '-')
        self.assertEqual(calculation.result, -7.3)

    def test_post_endpoint_subtract_invalid_num1(self):
        data = {'operation': 'subtract', 'num1': 'invalid', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_subtract_missing_num2(self):
        data = {'operation': 'subtract', 'num1': 15.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiply_positive(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 3.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.5)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 2.5)
        self.assertEqual(calculation.num2, 3.0)
        self.assertEqual(calculation.operator, '*')
        self.assertEqual(calculation.result, 7.5)

    def test_post_endpoint_multiply_zero_negative(self):
        data = {'operation': 'multiply', 'num1': -4.2, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -4.2)
        self.assertEqual(calculation.num2, 0.0)
        self.assertEqual(calculation.operator, '*')
        self.assertEqual(calculation.result, 0.0)

    def test_post_endpoint_multiply_invalid_num2(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 'invalid'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiply_missing_num2(self):
        data = {'operation': 'multiply', 'num1': 10.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_divide_positive(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operator, '/')
        self.assertEqual(calculation.result, 5.0)

    def test_post_endpoint_divide_negative(self):
        data = {'operation': 'divide', 'num1': -7.5, 'num2': 2.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -3.0)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, -7.5)
        self.assertEqual(calculation.num2, 2.5)
        self.assertEqual(calculation.operator, '/')
        self.assertEqual(calculation.result, -3.0)

    def test_post_endpoint_divide_by_zero(self):
        data = {'operation': 'divide', 'num1': 5.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_divide_invalid_num2(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 'invalid_string'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_delete_endpoint(self):
      response = self.client.delete(self.calculator_url)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['message'], 'Result cleared')
      response = self.client.get(self.calculator_url)
      self.assertEqual(response.data['current_result'], 0.0)