from django.shortcuts import render
from exams.models import Exam
from monitoring.models import ViolationEvent
from django.contrib.auth.decorators import login_required
from accounts.models import UserProfile
from django.shortcuts import redirect
from exams.models import Question
from django.contrib.auth.models import User
from django.db.models import Count

def home(request):

    return render(
        request,
        'home.html'
    )

@login_required
def student_dashboard(request):

    exams = Exam.objects.all()

    total_exams = exams.count()

    total_violations = ViolationEvent.objects.count()

    context = {

        'exams': exams,

        'total_exams': total_exams,

        'total_violations': total_violations,

    }

    return render(
        request,
        'dashboard/student_dashboard.html',
        context
    )

@login_required
def instructor_dashboard(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if profile.role != 'instructor':
        return redirect(
            'student_dashboard'
        )

    exams = Exam.objects.all()

    context = {

        'exams': exams,
        'total_exams': exams.count(),
        'total_questions': Question.objects.count(),
        'violations': ViolationEvent.objects.count(),

    }

    return render(
        request,
        'dashboard/instructor_dashboard.html',
        context
    )
@login_required
def admin_dashboard(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    if profile.role != 'admin':
        return redirect('student_dashboard')
    
    students = ViolationEvent.objects.values(
    'student__username'
).annotate(
    total=Count('id')
)
    recent_exams = Exam.objects.all().order_by('-id')[:5]
    
    context = {

        'users': User.objects.count(),

        'exams': Exam.objects.count(),

        'violations_count': ViolationEvent.objects.count(),

        'recent_exams': recent_exams,

    }

    return render(
        request,
        'dashboard/admin_dashboard.html',
        context
    )
@login_required
def statistics(request):

    profile = UserProfile.objects.get(
        user=request.user
    )

    context = {

        'exams': Exam.objects.count(),

        'questions': Question.objects.count(),

        'violations': ViolationEvent.objects.count(),

        'role': profile.role,
    }

    return render(
        request,
        'dashboard/statistics.html',
        context
    )
@login_required
def reports(request):

    return render(
        request,
        'dashboard/reports.html'
    )


@login_required
def exam_history(request):

    return render(
        request,
        'dashboard/exam_history.html'
    )