from django.contrib import admin
from .models import exams, courses, questions_bank, question_types, exam_session_student

admin.site.register(exams)
admin.site.register(courses)
admin.site.register(questions_bank)
admin.site.register(question_types)
admin.site.register(exam_session_student)