from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    result = 0.0  # Store the current calculation result

    def get(self, request):
        """Retrieves the current result and recent calculations."""
        recent_calculations = Calculation.objects.all().order_by('-timestamp')[:5]  # Get the 5 most recent calculations
        serializer = CalculationSerializer(recent_calculations, many=True)
        return Response({
            'current_result': self.result,
            'recent_calculations': serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request):
        """Performs a calculation based on the provided operation."""
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({'error': 'Missing parameters'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({'error': 'Invalid number format'}, status=status.HTTP_400_BAD_REQUEST)

        if operation == 'add':
            result = num1 + num2
            operator = '+'
        elif operation == 'subtract':
            result = num1 - num2
            operator = '-'
        elif operation == 'multiply':
            result = num1 * num2
            operator = '*'
        elif operation == 'divide':
            if num2 == 0:
                return Response({'error': 'Division by zero'}, status=status.HTTP_400_BAD_REQUEST)
            result = num1 / num2
            operator = '/'
        else:
            return Response({'error': 'Invalid operation'}, status=status.HTTP_400_BAD_REQUEST)

        self.result = result  # Update the stored result
        calculation_data = {'num1': num1, 'num2': num2, 'operator': operator, 'result': result}
        serializer = CalculationSerializer(data=calculation_data)

        if serializer.is_valid():
            serializer.save()
            return Response({'result': result, 'message': f'{num1} {operator} {num2} = {result}'}, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """Clears the current result."""
        self.result = 0.0
        return Response({'message': 'Result cleared'}, status=status.HTTP_200_OK)