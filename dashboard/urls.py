from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'student-dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),

    path(
        'instructor-dashboard/',
        views.instructor_dashboard,
        name='instructor_dashboard'
    ),

    path(
        'admin-dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),
    path(
    'reports/',
    views.reports,
    name='reports'
),

path(
    'exam-history/',
    views.exam_history,
    name='exam_history'
),
path(
    'statistics/',
    views.statistics,
    name='statistics'
),

]