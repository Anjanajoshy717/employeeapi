from rest_framework.response import Response
from rest_framework import status
from employee.models import Employee
from employee.serializers import EmployeeSerializer
from employee.serializers import UserSerializer
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
class EmployeeView(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticated]
    queryset =Employee.objects.all()
    serializer_class = EmployeeSerializer

class UserView(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class LogoutView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'message': 'logout successful'}, status=status.HTTP_200_OK)
