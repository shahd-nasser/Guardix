from django.urls import path
from . import views

urlpatterns = [

    path(
        'exam-list/',
        views.exam_list,
        name='exam_list'
    ),

    path(
        'create-exam/',
        views.create_exam,
        name='create_exam'
    ),

    path(
        'add-question/<int:exam_id>/',
        views.add_question,
        name='add_question'
    ),

    path(
        'take-exam/<int:exam_id>/',
        views.take_exam,
        name='take_exam'
    ),

    path(
    'submit-exam/<int:exam_id>/',
    views.submit_exam,
    name='submit_exam'
),
path(
    'upload-question-bank/',
    views.upload_question_bank,
    name='upload_question_bank'
),
path(
    'delete-exam/<int:exam_id>/',
    views.delete_exam,
    name='delete_exam'
),
path(
    'exam-result/<int:exam_id>/',
    views.exam_result,
    name='exam_result'
),
path(
    'update-exam/<int:exam_id>/',
    views.update_exam,
    name='update_exam'
),

path(
    'exam-timer/<int:exam_id>/',
    views.exam_timer,
    name='exam_timer'
),
path(
    'update-questions/<int:exam_id>/',
    views.update_questions,
    name='update_questions'
),
path(
    'update-question/<int:question_id>/',
    views.update_question,
    name='update_question'
),
]
