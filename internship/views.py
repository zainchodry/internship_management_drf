from rest_framework import generics, permissions
from .models import *
from .serializers import *
from .permissions import IsStudent, IsCompany, IsMentor
from rest_framework.response import Response

class CompanyProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = CompanyProfileSerializer

    def get_object(self):
        profile, created = CompanyProfile.objects.get_or_create(user=self.request.user)
        return profile


class InternshipCreateView(generics.CreateAPIView):
    serializer_class = InternshipSerializer
    permission_classes = [IsCompany]

    def perform_create(self, serializer):
        serializer.save(company=self.request.user)


class InternshipListView(generics.ListAPIView):
    serializer_class = InternshipSerializer
    queryset = Internship.objects.all()


class InternshipDetailView(generics.RetrieveAPIView):
    serializer_class = InternshipSerializer
    queryset = Internship.objects.all()


class ApplyInternshipView(generics.CreateAPIView):
    serializer_class = InternshipApplicationSerializer
    permission_classes = [IsStudent]

    def perform_create(self, serializer):
        internship = serializer.validated_data["internship"]
        serializer.save(student=self.request.user, internship=internship)


class ApplicationUpdateStatusView(generics.UpdateAPIView):
    serializer_class = InternshipApplicationSerializer
    queryset = InternshipApplication.objects.all()
    permission_classes = [IsCompany]


class MentorAssignView(generics.CreateAPIView):
    serializer_class = MentorAssignmentSerializer
    permission_classes = [IsCompany]


class ProgressReportCreateView(generics.CreateAPIView):
    serializer_class = ProgressReportSerializer
    permission_classes = [IsStudent]


class EvaluationCreateView(generics.CreateAPIView):
    serializer_class = EvaluationSerializer
    permission_classes = [IsMentor | IsCompany]
