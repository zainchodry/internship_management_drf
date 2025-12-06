from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count
from accounts.models import User
from departments.models import Department
from internship.models import Internship, InternshipApplication
from .serializers import (
    AdminDashboardSerializer,
    TeacherDashboardSerializer,
    StudentDashboardSerializer
)
from .permissions import IsAdmin, IsTeacher, IsStudent


class AdminDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):

        data = {
            "total_departments": Department.objects.count(),
            "total_internships": Internship.objects.count(),
            "total_students": User.objects.filter(user_type="student").count(),
            "total_applications": InternshipApplication.objects.count(),
            "approved_applications": InternshipApplication.objects.filter(status="approved").count(),
            "rejected_applications": InternshipApplication.objects.filter(status="rejected").count(),
        }

        serializer = AdminDashboardSerializer(data)
        return Response(serializer.data)


class TeacherDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsTeacher]

    def get(self, request):
        internships = Internship.objects.filter(created_by=request.user)
        applications = InternshipApplication.objects.filter(internship__created_by=request.user)

        data = {
            "total_internships": internships.count(),
            "total_applications": applications.count(),
            "approved": applications.filter(status="approved").count(),
            "rejected": applications.filter(status="rejected").count(),
            "pending": applications.filter(status="pending").count(),
        }

        serializer = TeacherDashboardSerializer(data)
        return Response(serializer.data)


class StudentDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsStudent]

    def get(self, request):
        applications = InternshipApplication.objects.filter(student=request.user)

        data = {
            "total_applications": applications.count(),
            "approved": applications.filter(status="approved").count(),
            "rejected": applications.filter(status="rejected").count(),
            "pending": applications.filter(status="pending").count(),
        }

        serializer = StudentDashboardSerializer(data)
        return Response(serializer.data)
