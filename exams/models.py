from django.db import models
from django.contrib.auth.models import User


class Exam(models.Model):

    title = models.CharField(max_length=200)

    duration = models.IntegerField()

    instructor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    start_time = models.DateTimeField(
        null=True,
        blank=True
    )

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    result_visibility = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.title

    def __str__(self):
        return self.title


class Question(models.Model):

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE
    )

    question_text = models.TextField()

    option1 = models.CharField(max_length=255)

    option2 = models.CharField(max_length=255)

    option3 = models.CharField(max_length=255)

    option4 = models.CharField(max_length=255)

    correct_answer = models.CharField(
        max_length=255
    )

    def __str__(self):
        return self.question_text


class StudentAnswer(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    selected_answer = models.CharField(
        max_length=255
    )
class ExamResult(models.Model):
        student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
        exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE
    )
        score = models.IntegerField()
        total_questions = models.IntegerField()
        submitted_at = models.DateTimeField(
        auto_now_add=True
    )
class Meta:

        unique_together = (
            'student',
            'exam'
        )

def __str__(self):

        return f"{self.student.username} - {self.exam.title}"

    
    
