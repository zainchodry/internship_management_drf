from django.urls import path
from .views import *

urlpatterns = [
    path("company/profile/", CompanyProfileView.as_view()),

    path("internships/", InternshipListView.as_view()),
    path("internships/create/", InternshipCreateView.as_view()),
    path("internships/<int:pk>/", InternshipDetailView.as_view()),

    path("apply/", ApplyInternshipView.as_view()),
    path("application/<int:pk>/update/", ApplicationUpdateStatusView.as_view()),

    path("assign-mentor/", MentorAssignView.as_view()),

    path("progress/", ProgressReportCreateView.as_view()),

    path("evaluate/", EvaluationCreateView.as_view()),
]
