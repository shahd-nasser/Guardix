from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from exams.models import Exam, ExamResult
from .models import ViolationEvent
from accounts.models import UserProfile


@login_required
def record_tab_switch(request):
    if request.method == 'POST':
        exam_id = request.POST.get('exam_id')
        exam = get_object_or_404(Exam, id=exam_id)

        ViolationEvent.objects.create(
            student=request.user,
            exam=exam,
            violation_type='Tab Switching'
        )
    return JsonResponse({'status': 'ok'})


@login_required
def record_copy(request):
    if request.method == 'POST':
        exam_id = request.POST.get('exam_id')
        exam = get_object_or_404(Exam, id=exam_id)

        ViolationEvent.objects.create(
            student=request.user,
            exam=exam,
            violation_type='Copy Attempt'
        )
    return JsonResponse({'status': 'ok'})


@login_required
def record_paste(request):
    if request.method == 'POST':
        exam_id = request.POST.get('exam_id')
        exam = get_object_or_404(Exam, id=exam_id)

        ViolationEvent.objects.create(
            student=request.user,
            exam=exam,
            violation_type='Paste Attempt'
        )
    return JsonResponse({'status': 'ok'})


@login_required
def record_window_blur(request):
    if request.method == 'POST':
        exam_id = request.POST.get('exam_id')
        exam = get_object_or_404(Exam, id=exam_id)

        ViolationEvent.objects.create(
            student=request.user,
            exam=exam,
            violation_type='Window Blur'
        )
    return JsonResponse({'status': 'ok'})


@login_required
def cheating_report(request):

    results = ExamResult.objects.select_related('student', 'exam')

    reports = []

    for result in results:

        violations = ViolationEvent.objects.filter(
            student=result.student,
            exam=result.exam
        )

        reports.append({
            'student': result.student,
            'exam': result.exam,
            'score': result.score,
            'total_questions': result.total_questions,

            'tab_switch_count': violations.filter(violation_type='Tab Switching').count(),
            'copy_count': violations.filter(violation_type='Copy Attempt').count(),
            'paste_count': violations.filter(violation_type='Paste Attempt').count(),
            'window_blur_count': violations.filter(violation_type='Window Blur').count(),

            'total_violations': violations.count(),
        })

    return render(request, 'monitoring/report.html', {
        'violations': reports
    })

@login_required
def download_report(request):

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Guardix_Report.pdf"'

    doc = SimpleDocTemplate(response)
    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph("Guardix Cheating Report", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 20))

    table_data = [[
        "Student", "Exam", "Score",
        "Tab", "Copy", "Paste", "Blur", "Total"
    ]]

    results = ExamResult.objects.select_related('student', 'exam')

    for r in results:

        violations = ViolationEvent.objects.filter(
            student=r.student,
            exam=r.exam
        )

        table_data.append([
            r.student.username,
            r.exam.title,
            f"{r.score}/{r.total_questions}",
            violations.filter(violation_type='Tab Switching').count(),
            violations.filter(violation_type='Copy Attempt').count(),
            violations.filter(violation_type='Paste Attempt').count(),
            violations.filter(violation_type='Window Blur').count(),
            violations.count()
        ])

    table = Table(table_data)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E88E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
    ]))

    elements.append(table)
    doc.build(elements)

    return response


@login_required
def delete_violation(request, violation_id):

    profile = get_object_or_404(UserProfile, user=request.user)

    if profile.role not in ['admin', 'instructor']:
        return redirect('student_dashboard')

    violation = get_object_or_404(ViolationEvent, id=violation_id)
    violation.delete()

    messages.success(request, "Violation deleted successfully.")
    return redirect('cheating_report')


@login_required
def clear_violations(request):

    profile = get_object_or_404(UserProfile, user=request.user)

    if profile.role not in ['admin', 'instructor']:
        return redirect('student_dashboard')

    ViolationEvent.objects.all().delete()

    messages.success(request, "All violations deleted successfully.")
    return redirect('cheating_report')

@login_required
def violation_list(request):

    violations = ViolationEvent.objects.order_by('-created_at')

    return render(request, 'monitoring/violation_list.html', {
        'violations': violations
    })


@login_required
def student_report(request):

    profile = get_object_or_404(UserProfile, user=request.user)

    if profile.role == 'student':
        return redirect('student_dashboard')

    reports = ViolationEvent.objects.filter(student=request.user)

    return render(request, 'monitoring/student_report.html', {
        'reports': reports,
        'total': reports.count()
    })