from django.db import models

class Member(models.Model):
    MEMBERSHIP_CHOICES = [
        ('Basic', 'Basic (1 Month)'),
        ('Standard', 'Standard (3 Months)'),
        ('Premium', 'Premium (6 Months)'),
        ('VIP', 'VIP Annual (12 Months)'),
    ]

    name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    membership = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES,
        default='Basic'
    )

    def __str__(self):
        return f"{self.name} ({self.membership})"
