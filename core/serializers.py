from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    is_senior = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'position', 'age', 'salary', 'is_senior']

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError()
        return value

    def get_is_senior(self, obj):
        return obj.age >= 40
