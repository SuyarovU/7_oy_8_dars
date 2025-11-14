from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    grade = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = ['id', 'name', 'subject', 'score', 'grade']

    def validate_score(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Score 0 dan 100 gacha bo'lishi kerak.")
        return value

    def get_grade(self, obj):
        if obj.score >= 90:
            return "A"
        elif obj.score >= 80:
            return "B"
        elif obj.score >= 70:
            return "C"
        elif obj.score >= 60:
            return "D"
        return "F"
