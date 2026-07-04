from django.http import JsonResponse
from .models import ViolationEvent
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import CheatingReport
from exams.models import Exam
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.db.models import Max
from reportlab.platypus import *
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from accounts.models import UserProfile
from django.contrib import messages

@login_required
def record_tab_switch(request):

    if request.method == 'POST':

        exam_id = request.POST.get(
            'exam_id'
        )

        exam = Exam.objects.get(
            id=exam_id
        )

        ViolationEvent.objects.create(
            student=request.user,
            exam=exam,
            violation_type='Tab Switching'
        )

        return JsonResponse(
            {'status': 'ok'}
        )


def violation_list(request):
    violations = ViolationEvent.objects.order_by(
    '-created_at'
)

    return render(
        request,
        'monitoring/violation_list.html',
        {
            'violations': violations
        }
    )
from django.db.models import Count
from django.db.models import Q
@login_required
def cheating_report(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if profile.role not in [
        'admin',
        'instructor'
    ]:
        return redirect(
            'student_dashboard'
        )

    violations = ViolationEvent.objects.all().order_by(
        '-created_at'
    )

    return render(
        request,
        'monitoring/report.html',
        {
            'violations': violations
        }
    )
@login_required
def record_copy(request):

    exam_id = request.POST.get(
        'exam_id'
    )

    exam = Exam.objects.get(
        id=exam_id
    )

    ViolationEvent.objects.create(
        student=request.user,
        exam=exam,
        violation_type='Copy Attempt'
    )

    return JsonResponse(
        {'status':'ok'}
    )

@login_required
def record_paste(request):

    exam_id = request.POST.get(
        'exam_id'
    )

    exam = Exam.objects.get(
        id=exam_id
    )

    ViolationEvent.objects.create(
        student=request.user,
        exam=exam,
        violation_type='Paste Attempt'
    )

    return JsonResponse(
        {'status':'ok'}
    )

from django.http import HttpResponse
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from django.utils import timezone
from monitoring.models import ViolationEvent

from django.http import HttpResponse
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from django.utils import timezone
from .models import ViolationEvent


def download_report(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename=Guardix_Report.pdf'

    doc = SimpleDocTemplate(response)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Guardix Cheating Report",
            styles['Title']
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            f"Generated At: {timezone.now()}",
            styles['Normal']
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    data = [[
        'Student',
        'Exam',
        'Violation',
        'Time'
    ]]

    reports = ViolationEvent.objects.all()

    for r in reports:

        data.append([
            str(r.student.username),
            str(r.exam.title),
            r.violation_type,
            r.created_at.strftime(
                "%Y-%m-%d %H:%M"
            )
        ])

    table = Table(data)

    table.setStyle(
        TableStyle([

            (
                'BACKGROUND',
                (0, 0),
                (-1, 0),
                colors.darkblue
            ),

            (
                'TEXTCOLOR',
                (0, 0),
                (-1, 0),
                colors.white
            ),

            (
                'GRID',
                (0, 0),
                (-1, -1),
                1,
                colors.black
            ),

            (
                'ROWBACKGROUNDS',
                (0, 1),
                (-1, -1),
                [
                    colors.whitesmoke,
                    colors.lightgrey
                ]
            )
        ])
    )

    elements.append(table)

    doc.build(elements)

    return response
@login_required
def student_report(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if profile.role == 'student':
        return redirect(
            'student_dashboard'
        )

    reports = ViolationEvent.objects.filter(
        student=request.user
    )

    total = reports.count()

    tab_count = reports.filter(
        violation_type='Tab Switching'
    ).count()

    copy_count = reports.filter(
        violation_type='Copy Attempt'
    ).count()

    paste_count = reports.filter(
        violation_type='Paste Attempt'
    ).count()

    blur_count = reports.filter(
        violation_type='Window Blur'
    ).count()

    return render(
        request,
        'monitoring/student_report.html',
        {
            'reports': reports,
            'total': total,
            'tab_count': tab_count,
            'copy_count': copy_count,
            'paste_count': paste_count,
            'blur_count': blur_count,
        }
    )
@login_required
def record_window_blur(request):

    if request.method == 'POST':

        exam_id = request.POST.get(
            'exam_id'
        )

        exam = Exam.objects.get(
            id=exam_id
        )

        ViolationEvent.objects.create(
            student=request.user,
            exam=exam,
            violation_type='Window Blur'
        )

    return JsonResponse({
        'status':'ok'
    })

@login_required
def delete_violation(request, violation_id):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if profile.role not in [
        'admin',
        'instructor'
    ]:
        return redirect(
            'student_dashboard'
        )

    violation = get_object_or_404(
        ViolationEvent,
        id=violation_id
    )

    violation.delete()
    messages.success(
    request,
    'Violation deleted successfully.'
)
    return redirect(
        'cheating_report'
    )
@login_required
def clear_violations(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if profile.role not in [
        'admin',
        'instructor'
    ]:
        return redirect(
            'student_dashboard'
        )

    ViolationEvent.objects.all().delete()
    messages.success(
    request,
    'All violations deleted successfully.'
)
    return redirect(
        'cheating_report'
    )