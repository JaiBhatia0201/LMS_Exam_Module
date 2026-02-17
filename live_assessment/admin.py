from django.contrib import admin
from .models import QuestionMetaData, LiveExamSession, StudentResponse

admin.site.register(QuestionMetaData)
admin.site.register(LiveExamSession)
admin.site.register(StudentResponse)