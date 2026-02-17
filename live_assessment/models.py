from django.db import models
from django.contrib.auth.models import User
from core_erp.models import questions_bank, exams, exam_student

# 1. The Moodle Extension
class QuestionMetaData(models.Model):
    parent_question = models.OneToOneField(questions_bank, on_delete=models.CASCADE, related_name='live_metadata')

    QUESTION_TYPES = [
        ('MCQ', 'Multiple Choice'),
        ('CODE', 'Code Compiler'),
        ('TEXT', 'Short Answer'),
    ]
    type_discriminator = models.CharField(max_length=10, choices=QUESTION_TYPES)

    # Stores {"options": ["A", "B"], "correct": "A"}
    data = models.JSONField(default=dict)

# 2. The Live Lobby
class LiveExamSession(models.Model):
    parent_exam = models.OneToOneField(exams, on_delete=models.CASCADE, related_name='live_session')
    
    # The projected PIN (e.g., "X7K-9P2")
    access_code = models.CharField(max_length=6, unique=True)
    is_active = models.BooleanField(default=False)

    # For the "Kill Switch"
    is_paused = models.BooleanField(default=False)

    current_question_index = models.IntegerField(default=0)
    started_at = models.DateTimeField(null=True, blank=True)

    STATUS_CHOICES =[
        ('LOBBY', 'Waiting Room'),
        ('LIVE', 'Exam In Progress'),
        ('ENDED', 'Finished'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='LOBBY')

# 3. Student Answers (The "Save Draft" feature)
class StudentResponse(models.Model):
    session = models.ForeignKey(LiveExamSession, on_delete=models.CASCADE)
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(questions_bank, on_delete=models.CASCADE)

    # What they typed/selected
    answer_data = models.JSONField()

    is_submitted = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now=True)

    # For forensic logs (tab switching count)
    violation_count = models.IntegerField(default=0)