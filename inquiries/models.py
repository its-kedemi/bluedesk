
from django.db import models


class Inquiry(models.Model):

    SERVICE_CHOICES = [
        ("IT Support", "IT Support"),
        ("Managed IT Services", "Managed IT Services"),
        ("Cloud Services", "Cloud Services"),
        ("Cybersecurity", "Cybersecurity"),
        ("Website Development", "Website Development"),
        ("Business Email", "Business Email"),
        ("Other", "Other"),
    ]

    full_name = models.CharField(max_length=150)
    business_email = models.EmailField()
    phone = models.CharField(max_length=30)
    company_name = models.CharField(max_length=150, blank=True)
    service = models.CharField(
        max_length=100,
        choices=SERVICE_CHOICES
    )
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Customer Inquiry"
        verbose_name_plural = "Customer Inquiries"

    def __str__(self):
        return f"{self.full_name} - {self.service}"
