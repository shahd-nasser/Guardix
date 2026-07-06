from django.shortcuts import render, redirect
from .models import Exam
from .models import Exam, Question, StudentAnswer
from .forms import UploadFileForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from monitoring.models import ViolationEvent
from django.contrib import messages
from accounts.models import UserProfile
from django.http import JsonResponse
from .models import ExamResult
@login_required
def exam_list(request):

    exams = Exam.objects.all()

    for exam in exams:

        exam.student_submitted = StudentAnswer.objects.filter(
            student=request.user,
            question__exam=exam
        ).exists()

    return render(
        request,
        'exams/exam_list.html',
        {
            'exams': exams
        }
    )


@login_required
def create_exam(request):

    if request.method == 'POST':

        title = request.POST['title']
        duration = request.POST['duration']

        start_time = request.POST.get(
            'start_time'
        )

        end_time = request.POST.get(
            'end_time'
        )

        Exam.objects.create(
            title=title,
            duration=duration,
            instructor=request.user,
            start_time=start_time,
            end_time=end_time
        )
        
        messages.success(
        request,
    'Exam created successfully.'
)
        return redirect(
            'exam_list'
        )

    return render(
        request,
        'exams/create_exam.html'
    )
def add_question(request, exam_id):

    exam = Exam.objects.get(id=exam_id)

    if request.method == 'POST':

        Question.objects.create(
            exam=exam,
            question_text=request.POST['question_text'],
            option1=request.POST['option1'],
            option2=request.POST['option2'],
            option3=request.POST['option3'],
            option4=request.POST['option4'],
            correct_answer=request.POST['correct_answer']
        )

    return render(
        request,
        'exams/add_question.html',
        {'exam': exam}
    )
@login_required
def take_exam(request, exam_id):

    exam = Exam.objects.get(
        id=exam_id
    )

    submitted = StudentAnswer.objects.filter(
        student=request.user,
        question__exam=exam
    ).exists()

    if submitted:

        return render(
            request,
            'exams/already_submitted.html'
        )

    questions = Question.objects.filter(
        exam=exam
    )

    return render(
        request,
        'exams/take_exam.html',
        {
            'exam': exam,
            'questions': questions
        }
    )

@login_required
def submit_exam(request, exam_id):

    exam = Exam.objects.get(id=exam_id)

    questions = Question.objects.filter(exam=exam)

    score = 0

    StudentAnswer.objects.filter(
        student=request.user,
        question__exam=exam
    ).delete()

    for question in questions:

        answer = request.POST.get(f'question_{question.id}')

        if answer:

            StudentAnswer.objects.create(
                student=request.user,
                question=question,
                selected_answer=answer
            )

            if answer == question.correct_answer:
                score += 1

    ExamResult.objects.update_or_create(
        student=request.user,
        exam=exam,
        defaults={
            'score': score,
            'total_questions': questions.count()
        }
    )

    request.session['score'] = score

    return redirect('exam_result', exam_id=exam.id)

def upload_question_bank(request):

    form = UploadFileForm()

    return render(

        request,

        'exams/upload_question_bank.html',

        {

            'form': form

        }

    )
@login_required
def delete_exam(request, exam_id):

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

    exam = get_object_or_404(
        Exam,
        id=exam_id
    )

    exam.delete()

    messages.success(
        request,
        'Exam deleted successfully.'
    )

    return redirect(
        'exam_list'
    )

@login_required
def update_exam(request, exam_id):

    exam = Exam.objects.get(
        id=exam_id
    )

    if request.method == 'POST':

        exam.title = request.POST['title']
        exam.duration = request.POST['duration']

        exam.save()
        messages.success(
        request,
    'Exam updated successfully.'
)
        return redirect(
            'exam_list'
        )

    return render(
        request,
        'exams/update_exam.html',
        {
            'exam': exam
        }
    )

@login_required
def exam_result(request, exam_id):

    exam = Exam.objects.get(
        id=exam_id
    )

    total = Question.objects.filter(
        exam=exam
    ).count()

    score = request.session.get(
        'score',
        0
    )

    percentage = 0

    if total > 0:
        percentage = round(
            (score / total) * 100,
            2
        )

    return render(
        request,
        'exams/exam_result.html',
        {
            'exam': exam,
            'score': score,
            'total': total,
            'percentage': percentage
        }
    )
from .models import Exam, Question
@login_required
def add_question(request, exam_id):

    exam = Exam.objects.get(id=exam_id)

    if request.method == 'POST':

        question_text = request.POST['question_text']
        option1 = request.POST['option1']
        option2 = request.POST['option2']
        option3 = request.POST['option3']
        option4 = request.POST['option4']
        correct_answer = request.POST['correct_answer']

        Question.objects.create(
            exam=exam,
            question_text=question_text,
            option1=option1,
            option2=option2,
            option3=option3,
            option4=option4,
            correct_answer=correct_answer
        )
        messages.success(
        request,
        'Question added successfully.'
)
        return redirect(
            'add_question',
            exam_id=exam.id
        )

    questions = Question.objects.filter(
        exam=exam
    )

    return render(
        request,
        'exams/add_question.html',
        {
            'exam': exam,
            'questions': questions
        }
    )
@login_required
def update_questions(request, exam_id):

    exam = get_object_or_404(
        Exam,
        id=exam_id
    )

    questions = Question.objects.filter(
        exam=exam
    )

    return render(
        request,
        'exams/update_questions.html',
        {
            'exam': exam,
            'questions': questions,
        }
    )
@login_required
def update_question(request, question_id):

    question = get_object_or_404(
        Question,
        id=question_id
    )

    if request.method == 'POST':

        question.question_text = request.POST.get(
            'question_text'
        )

        question.option1 = request.POST.get(
            'option1'
        )

        question.option2 = request.POST.get(
            'option2'
        )

        question.option3 = request.POST.get(
            'option3'
        )

        question.option4 = request.POST.get(
            'option4'
        )

        question.correct_answer = request.POST.get(
            'correct_answer'
        )

        question.save()

        return redirect(
            'update_questions',
            exam_id=question.exam.id
        )

    return redirect(
        'update_questions',
        exam_id=question.exam.id
    )
@login_required
def exam_timer(request, exam_id):

    exam = get_object_or_404(
        Exam,
        id=exam_id
    )

    return JsonResponse({
        'duration': exam.duration
    })
