from django.urls import path
from .views import *

urlpatterns = [
    path('', DepartmentListCreateView.as_view(), name="departments"),
    path('<int:pk>/', DepartmentDetailView.as_view(), name="department-detail"),
]
