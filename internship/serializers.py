from rest_framework import serializers
from .models import Internship, InternshipApplication, ProgressReport, Evaluation, MentorAssignment, CompanyProfile


class CompanyProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyProfile
        fields = "__all__"
        read_only_fields = ["user"]


class InternshipSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source="company.full_name", read_only=True)

    class Meta:
        model = Internship
        fields = "__all__"
        read_only_fields = ["company", "created_at"]


class InternshipApplicationSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source="student.fullname", read_only=True)

    class Meta:
        model = InternshipApplication
        fields = "__all__"
        read_only_fields = ["student", "status", "applied_at"]


class MentorAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = MentorAssignment
        fields = "__all__"
        read_only_fields = ["assigned_at"]


class ProgressReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgressReport
        fields = "__all__"
        read_only_fields = ["submitted_at"]


class EvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evaluation
        fields = "__all__"
        read_only_fields = ["created_at"]
