from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from .services import parse_aiken_file
from core_erp.models import courses, questions_bank
from .models import LiveExamSession, StudentResponse, QuestionMetaData
from django.db.models import Count

def upload_questions(request):
    if request.method == 'POST' and request.FILES['question_file']:
        # 1. Get the file
        myfile = request.FILES['question_file']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        file_path = fs.path(filename)

        # 2. Get Course ID (For now, let's just pick the first course)
        first_course = courses.objects.first()

        if not first_course:
            # Create a dummy course if none exists
            first_course = courses.objects.create(course_name="Python Basics", course_code="CS101")

        # 3. Run the Parser
        try:
            count = parse_aiken_file(file_path, first_course.id, request.user)
            messages.success(request, f"Successfully imported {count} questions!")
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
        
        return redirect('upload_questions')
    
    return render(request, 'upload.html')

def join_exam(request):
    if request.method == 'POST':
        pin = request.POST.get('access_code')
        # 1. Verify PIN
        session = LiveExamSession.objects.filter(access_code=pin, is_active=True).first()

        if session:
            # Success! Save session ID in browser cookie/session so they stay logged in
            request.session['active_exam_id'] = session.id
            return redirect('take_live_exam')
        else:
            messages.error(request, "Invalid PIN or Exam not active.")
    
    return render(request, 'student/join_lobby.html')

@login_required(login_url='/admin/login/')
def take_live_exam(request):
    # 1. Get the active session from browser storage
    session_id = request.session.get('active_exam_id')
    if not session_id:
        return redirect('join_exam')
    
    session = get_object_or_404(LiveExamSession, id=session_id)

    # WAITING ROOM
    if session.status == 'LOBBY':
        return render(request, 'student/waiting_room.html', {'session': session})
    
    if session.status == 'ENDED':
        return render(request, 'student/finished.html')

    # 2. HANDLE SAVING
    if request.method == 'POST':
        question_id = request.POST.get('question_id')
        answer_text = request.POST.get('answer')
        current_index = int(request.POST.get('current_index', 0))

        # Save or Update the answer in the DB
        question = get_object_or_404(questions_bank, id=question_id)

        # Use update_or_create so no duplicates when fixing an answer
        StudentResponse.objects.update_or_create(
            session=session,
            student=request.user,
            question=question,
            defaults={'answer_data': {'text': answer_text}}
        )

        # Redirect to the NEXT question
        next_idx = current_index + 1
        return redirect(f'/live_exam/?q={next_idx}')


    # 3. Get Questions for this Course
    course = session.parent_exam.course
    questions = questions_bank.objects.filter(course=course)

    q_index = int(request.GET.get('q', 0))

    if q_index >= questions.count():
        return render(request, 'student/finished.html')
    
    current_question = questions[q_index]

    # 4. Fetch the Moodel MetaData (Options)
    try:
        options = current_question.live_metadata.data.get('options', [])
    except:
        options = []
    
    context = {
        'session': session,
        'question': current_question,
        'options': options,
        'index': q_index,
        'total': questions.count()
    }
    return render(request, 'student/exam_interface.html', context)

@login_required(login_url='/admin/login/')
def professor_dashboard(request, session_id):
    session = get_object_or_404(LiveExamSession, id=session_id)

    # 1. HANDLE "START EXAM" CLICK
    if request.method == "POST":
        action = request.POST.get('action')
        if action == 'start':
            session.status = 'LIVE'
            session.save()
        elif action == 'end':
            session.status = 'ENDED'
            session.save()
        return redirect('professor_dashboard', session_id=session.id)
    
    # 2. GET LIVE DATA
    # Count how many students have joined this session
    student_count = StudentResponse.objects.filter(session=session).values('student').distinct().count()

    context = {
        'session': session,
        'student_count': student_count,
        'pin': session.access_code
    }
    return render(request, 'professor/dashboard.html', context)