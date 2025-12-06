from rest_framework import serializers

class AdminDashboardSerializer(serializers.Serializer):
    total_departments = serializers.IntegerField()
    total_internships = serializers.IntegerField()
    total_students = serializers.IntegerField()
    total_applications = serializers.IntegerField()
    approved_applications = serializers.IntegerField()
    rejected_applications = serializers.IntegerField()

class TeacherDashboardSerializer(serializers.Serializer):
    total_internships = serializers.IntegerField()
    total_applications = serializers.IntegerField()
    approved = serializers.IntegerField()
    rejected = serializers.IntegerField()
    pending = serializers.IntegerField()

class StudentDashboardSerializer(serializers.Serializer):
    total_applications = serializers.IntegerField()
    approved = serializers.IntegerField()
    rejected = serializers.IntegerField()
    pending = serializers.IntegerField()
