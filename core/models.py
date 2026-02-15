from django.db import models
import uuid

class OfferLetter(models.Model):
    STATUS_CHOICES = [
        ('Verified', 'Verified'),
        ('Suspicious', 'Suspicious'),
        ('Fake', 'Fake'),
    ]

    candidate_name = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    salary = models.CharField(max_length=100)
    joining_date = models.DateField()
    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Verified')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.candidate_name} - {self.company_name} ({self.status})"

class FakeReport(models.Model):
    company_name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    offer_letter_text = models.TextField()
    scam_reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report: {self.company_name}"

class Company(models.Model):
    name = models.CharField(max_length=255, unique=True)
    domain = models.CharField(max_length=255, blank=True, null=True)
    is_verified = models.BooleanField(default=True)

    def __str__(self):
        return self.name
