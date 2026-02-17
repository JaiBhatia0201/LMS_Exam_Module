"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from live_assessment.views import upload_questions, join_exam, take_live_exam, professor_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('import-questions/', upload_questions, name='upload_questions'),
    path('join/', join_exam, name='join_exam'),
    path('live_exam/', take_live_exam, name='take_live_exam'),
    path('dashboard/<int:session_id>/', professor_dashboard, name='professor_dashboard'),
]
