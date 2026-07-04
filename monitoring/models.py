from django.db import models
from accounts.models import User
from exams.models import Exam
from django.contrib.auth.models import User


class ViolationEvent(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE
    )

    violation_type = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.violation_type


class CheatingReport(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    cheating_probability = models.FloatField()

    total_violations = models.IntegerField()

    generated_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return str(
            self.cheating_probability
        )
