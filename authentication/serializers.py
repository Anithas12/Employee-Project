from rest_framework import serializers

from .models import Employee

from django.contrib.auth.models import User

class EmployeeSerializer(serializers.ModelSerializer) :

    class Meta :

        Model = Employee

        field = '__all__'


class RegisterSerializer(serializers.ModelSerializer) :

    class Meta :

        Model = User

        field = ['username','password']