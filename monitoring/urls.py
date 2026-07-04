from django.urls import path
from . import views


urlpatterns = [

    path(
    'record-tab-switch/',
    views.record_tab_switch,
    name='record_tab_switch'
),
    path(
    'violations/',
    views.violation_list,
    name='violations'
),
path(
    'cheating-report/',
    views.cheating_report,
    name='cheating_report'
),
path(
    'download-report/',
    views.download_report,
    name='download_report'
),
path(
'record-copy/',
views.record_copy,
name='record_copy'
),

path(
'record-paste/',
views.record_paste,
name='record_paste'
),
path(
    'student-report/',
    views.student_report,
    name='student_report'
),
path(
    'record-window-blur/',
    views.record_window_blur,
    name='record_window_blur'
),
path(
    'delete-violation/<int:violation_id>/',
    views.delete_violation,
    name='delete_violation'
),
path(
    'clear-violations/',
    views.clear_violations,
    name='clear_violations'
),
]