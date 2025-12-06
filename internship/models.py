from django.db import models
from accounts.models import User

class CompanyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="company_profile")
    company_name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    website = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.company_name


class Internship(models.Model):
    company = models.ForeignKey(User, on_delete=models.CASCADE, related_name="internships")
    title = models.CharField(max_length=200)
    description = models.TextField()
    skills_required = models.TextField()
    duration_weeks = models.IntegerField()
    stipend = models.IntegerField(default=0)
    openings = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class InternshipApplication(models.Model):
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    )

    internship = models.ForeignKey(Internship, on_delete=models.CASCADE, related_name="applications")
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="internship_applications")
    resume = models.FileField(upload_to="resumes/")
    cover_letter = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.full_name} - {self.internship.title}"

class MentorAssignment(models.Model):
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    mentor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mentor_assignments")

    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mentor_student")
    assigned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Mentor: {self.mentor.full_name} → {self.student.full_name}"

class ProgressReport(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    week_number = models.IntegerField()
    report = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Week {self.week_number} - {self.student.full_name}"

class Evaluation(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    evaluator = models.ForeignKey(User, on_delete=models.CASCADE, related_name="evaluator")
    rating = models.IntegerField()
    feedback = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.full_name} Evaluation"
