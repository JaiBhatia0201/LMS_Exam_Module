from django.db import models
from django.contrib.auth.models import User
#from institutes.models import institute_details, institute_programs, institute_revision
#from programs.models import program, program_revision
#from universities.models import university_details
#from classes.models import class_details
#from courses.models import course_outcomes, courses
from django.db.models import UniqueConstraint
#from academic_sessions.models import academic_sessions

class institute_details(models.Model): pass
class university_details(models.Model): pass
class program(models.Model): pass
class program_revision(models.Model): pass
class institute_programs(models.Model): pass
class institute_revision(models.Model): pass
class class_details(models.Model): pass
class courses(models.Model):
    course_name = models.CharField(max_length=255, default="Test Course")
    course_code = models.CharField(max_length=50, default="CS-101")

    def __str__(self):
        return self.course_code
    
class course_outcomes(models.Model): pass
class academic_sessions(models.Model): pass

# Create your models here.

class exam_assessment_types(models.Model):
    eat_name = models.CharField(max_length=255)
    eat_description = models.TextField(blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True)
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True)
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_assessment_types_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_assessment_types_updated_by"
    )
    updated_dt = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.eat_name
    

class exam_categories(models.Model):
    exam_cat_name = models.CharField(max_length=255)
    exam_cat_abbr = models.CharField(max_length=50, unique=True, blank=True, null=True)
    exam_cat_desc = models.TextField(blank=True, null=True)
    exam_cat_sequence = models.IntegerField(default=0, blank=True, null=True)
    exam_cat_question_wise = models.BooleanField(default=None, blank=True, null=True)
    exam_cat_pattern = models.CharField(max_length=255, blank=True, null=True)
    exam_cat_total_marks = models.IntegerField(blank=True, null=True)
    exam_cat_passing_marks = models.IntegerField(blank=True, null=True)
    exam_cat_exam_duration = models.IntegerField(default=60, blank=True, null=True)  # in minutes
    exam_cat_question_paper_needed = models.BooleanField(default=None, blank=True, null=True)
    exam_cat_no_of_question_paper_needed = models.IntegerField(default=0, blank=True, null=True)
    exam_cat_multiple_exams = models.BooleanField(default=False)  # This was created to allow multiple exams for the same category in a session
    exam_cat_multiple_exam_score_assessment_type = models.CharField(
        max_length=50, choices=[
            ('Addition', 'Addition'),
            ('Average', 'Average'),
            ('Ceiling Average', 'Ceiling Average'),
            ('Floor Average', 'Floor Average'),
            ('Maximum', 'Maximum'),
            ('Minimum', 'Minimum'),
            ('Weighted', 'Weighted')
        ], default='Addition', blank=True, null=True)
    exam_cat_student_approval_needed = models.BooleanField(default=False)
    exam_cat_eat = models.ForeignKey(
        exam_assessment_types, on_delete=models.SET_NULL, null=True, related_name="exam_categories_assessment_type")
    exam_cat_grace_marks_flag = models.BooleanField(default=False)  # This was created to allow grace marks for the exam category
    exam_cat_grace_marks = models.IntegerField(default=0, blank=True, null=True)  # This was created to allow grace marks for the exam category
    include_in_hall_ticket = models.BooleanField(default=False)  # This was created to include the exam category in the hall ticket
    penalty_applicable = models.BooleanField(default=False)  # This was created to allow penalty for the exam category
    keep_marks_anonymous = models.BooleanField(default=False)  # This was created to keep marks anonymous for the exam category
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True)
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True)
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_categories_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_categories_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.exam_cat_name
    
    class Meta:
        constraints = [
            UniqueConstraint(fields=['institute', 'exam_cat_abbr'], name='unique_institute_exam_cat_abbr')
        ]
    

class exam_sessions(models.Model):
    exam_session_name = models.CharField(max_length=255)
    exam_session_held_in = models.CharField(max_length=100, blank=True, null=True)
    exam_session_start_date = models.DateField()
    exam_session_end_date = models.DateField()
    exam_session_regular = models.BooleanField(default=True)
    exam_session_collect_exam_fees = models.BooleanField(default=False)
    exam_session_exam_form_released = models.BooleanField(default=False)
    exam_session_exam_form_released_dt = models.DateField(blank=True, null=True)
    exam_session_exam_form_submission_dt = models.DateField(blank=True, null=True)
    academic_session = models.ForeignKey(academic_sessions, on_delete=models.SET_NULL, default=None, null=True, blank=True, related_name="exam_sessions_academic_session")
    automatic_exam_generated = models.BooleanField(default=False)  # This was created to automatically generate exams for the session
    exam_seat_no_generated = models.BooleanField(default=False)
    exam_seat_no_generated_dt = models.DateField(blank=True, null=True)
    exam_seat_no_has_to_be_borrowed = models.BooleanField(default=False)
    exam_seat_no_to_be_borrowed_from = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, related_name="exam_sessions_borrowed_from")
    hallticket_year_or_other_notation = models.CharField(max_length=255, blank=True, null=True)  # This was created to allow year or other notation for the hall ticket
    hallticket_generated = models.BooleanField(default=False)
    hallticket_generated_dt = models.DateField(blank=True, null=True)
    hallticket_released = models.BooleanField(default=False)
    hallticket_released_dt = models.DateField(blank=True, null=True)
    grade_penalty = models.BooleanField(default=False)  # This was created to allow grade penalty for the exam session
    grade_penalty_level = models.IntegerField(blank=True, null=True)  # Bloom's Taxonomy Level
    freeze_marks = models.BooleanField(default=False)
    freeze_marks_dt = models.DateField(blank=True, null=True)
    #I need a field that would allow me to create exams for students having failed in not more that 2 years apart courses
    exam_year_difference_allowed = models.IntegerField(default=None, blank=True, null=True)
    release_student_results = models.BooleanField(default=False)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True)
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True)
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_sessions_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_sessions_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.exam_session_name
        

class exams(models.Model):
    exam_session = models.ForeignKey(exam_sessions, on_delete=models.SET_NULL, null=True, related_name="exam_session")
    stud_class = models.ForeignKey(class_details, on_delete=models.SET_NULL, null=True, related_name="exam_class")
    prog = models.ForeignKey(program, on_delete=models.SET_NULL, null=True, related_name="exam_prog")
    prog_rev = models.ForeignKey(program_revision, on_delete=models.SET_NULL, null=True, related_name="exam_prog_rev")
    institute_rev = models.ForeignKey(institute_revision, on_delete=models.SET_NULL, null=True, related_name="exam_institute_rev")
    institute_prog = models.ForeignKey(institute_programs, on_delete=models.SET_NULL, null=True, related_name="exam_institute_prog")
    course_sem = models.IntegerField()
    course = models.ForeignKey(courses, on_delete=models.SET_NULL, null=True, related_name="exam_course")
    exam_assessment_type = models.ForeignKey(
        exam_assessment_types, on_delete=models.SET_NULL, null=True, related_name="exam_assessment_type")
    direct_or_indirect = models.CharField(max_length=50, choices=[
        ('Direct', 'Direct'),
        ('Indirect', 'Indirect')
    ], default='Direct', blank=True, null=True)
    exam_category = models.ForeignKey(
        exam_categories, on_delete=models.SET_NULL, null=True, related_name="exam_category")
    total_marks = models.IntegerField()
    passing_marks = models.IntegerField(default=24, blank=True, null=True)
    exam_duration = models.IntegerField(default=60, blank=True, null=True)  # in minutes
    question_wise = models.BooleanField(default=None, blank=True, null=True)  # This was created to allow question-wise exams
    pattern = models.CharField(max_length=255, blank=True, null=True, default=None)  # This was created to allow pattern-based exams
    question_paper_needed = models.BooleanField(default=None, blank=True, null=True)
    no_of_question_paper_needed = models.IntegerField(default=1, blank=True, null=True)
    freeze_question_paper_flag = models.BooleanField(default=False) #This was created to freeze the question paper for the exam
    exam_questions_freeze = models.BooleanField(default=False)
    exam_questions_freeze_dt = models.DateField(blank=True, null=True)
    exam_date = models.DateField(null=True, blank=True)
    exam_question_paper_code = models.CharField(max_length=255, blank=True, null=True, unique=True)
    exam_start_time = models.TimeField(blank=True, null=True)
    student_approval_needed = models.BooleanField(default=False)
    exam_session = models.ForeignKey(
        exam_sessions, on_delete=models.SET_NULL, null=True, related_name="exam_session")
    freeze_student_list_flag = models.BooleanField(default=False) #This was creatd to freeze the list of students for the exam
    teaching_staff_assigned = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_teaching_staff_assigned")
    external_staff_assigned = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_external_staff_assigned")
    external_staff_manual = models.CharField(max_length=255, blank=True, null=True)
    grace_marks_flag = models.BooleanField(default=False)  # This was created to allow grace marks for the exam category
    grace_marks = models.IntegerField(default=0, blank=True, null=True)  # This was created to allow grace marks for the exam category
    penalty_applicable = models.BooleanField(default=False)  # This was created to allow penalty for the exam category
    keep_marks_anonymous = models.BooleanField(default=False)  # This was created to keep marks anonymous for the exam category
    freeze_marks = models.BooleanField(default=False)  # This was created to freeze marks for the exam category
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.prog_rev.prog_rev_name if self.prog_rev else 'No Program Revision'} - {self.exam_session.exam_session_name  if self.exam_session else 'No Exam Session'} - {self.stud_class.class_name if self.stud_class else 'No Class'} - {self.course.course_name if self.course else 'No Course'} - {self.exam_assessment_type.eat_name if self.exam_assessment_type else 'No Assessment Type'} - {self.exam_category.exam_cat_name if self.exam_category else 'No Category'} - {self.exam_date}"

    class Meta:
        constraints = [
            UniqueConstraint(fields=['exam_session', 'stud_class', 'prog', 'prog_rev', 'exam_category', 'course'], name='unique_exam_session_class_prog_category_course'),
        ]


class exam_student(models.Model):
    exam = models.ForeignKey(
        exams, on_delete=models.CASCADE, null=True, related_name="exam_student_exam")
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, null=True, related_name="exam_student_user")
    marks_scored = models.FloatField(null=True, blank=True)
    grade = models.CharField(max_length=2, default=None, null=True, blank=True)
    grade_point = models.FloatField(null=True, blank=True)
    result = models.CharField(
        max_length=50, choices=[
            ('Pass', 'Pass'),
            ('Pass with Grace Marks', 'Pass with Grace Marks'),
            ('Fail', 'Fail'),
            ('Absent', 'Absent'),
            ('CopyCase', 'CopyCase'),
            ('TermNotGranted','TermNotGranted'),
            ('NullAndVoid', 'NullAndVoid'),
            ('Debarred','Debarred'),
            ('Passed with Condonation', 'Passed with Condonation'),
            ('Passed with Council Marks', 'Passed with Council Marks'),
            ('Passed with Council Marks and Condonation', 'Passed with Council Marks and Condonation'),
        ], default=None, null=True, blank=True)
    status = models.CharField(
        max_length=50, choices=[
            ('Waiting for Approval', 'Waiting for Approval'),
            ('Not Approved', 'Not Approved'),
            ('Approved', 'Approved'),
            ('Accepted By Student', 'Accepted By Student'),
            ('Rejected By Student', 'Rejected By Student'),
            ('Getting Started', 'Getting Started')
        ], default='Getting Started')
    tng = models.BooleanField(default=False)  # TNG: Yes/No
    debarred = models.BooleanField(default=False)  # Debarred: Yes/No
    remarks = models.TextField(blank=True, null=True)
    exam_form_submitted = models.BooleanField(default=False)
    exam_form_submitted_dt = models.DateField(blank=True, null=True)
    rejection_by_student_remark = models.TextField(blank=True, null=True)
    provisional = models.BooleanField(default=False)  # Provisional: Yes/No
    council_marks_applied = models.BooleanField(default=False)
    council_marks = models.FloatField(null=True, blank=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_student_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_student_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_student_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_student_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.username} - {self.exam.exam_session.exam_session_name}"

    
class question_types(models.Model):
    question_type_name = models.CharField(max_length=255)
    question_type_desc = models.TextField(blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="question_types_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="question_types_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="question_types_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="question_types_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.question_type_name
    

class questions_bank(models.Model):
    course = models.ForeignKey(
        courses, on_delete=models.SET_NULL, null=True, related_name="questions_bank_course")
    bl_level = models.IntegerField(choices=[(i, f"Level {i}") for i in range(1, 7)], blank=True, null=True)  # Bloom's Taxonomy Level
    question_desc = models.TextField()
    marking_synoptic = models.TextField(blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="questions_bank_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="questions_bank_university")
    question_type = models.ForeignKey(
        question_types, on_delete=models.SET_NULL, null=True, related_name="questions_bank_question_type")
    image_url = models.URLField(blank=True, null=True)
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="questions_bank_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="questions_bank_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.question_desc} - {self.course.course_name if self.course else 'No Course'} - {self.question_type.question_type_name if self.question_type else 'No Question Type'} - {self.bl_level} - {self.created_by.get_full_name()}"


class exam_questions(models.Model):
    exam = models.ForeignKey(
        exams, on_delete=models.CASCADE, related_name="exam_questions_exam")
    question = models.ForeignKey(
        questions_bank, on_delete=models.CASCADE, related_name="exam_questions_question")
    question_label = models.CharField(max_length=255)
    question_sequence = models.IntegerField(default=None, blank=True, null=True)
    max_marks = models.FloatField()
    marking_synoptic = models.TextField(blank=True, null=True)
    students_attempted_count = models.IntegerField(default=0)
    students_above_cutoff_count = models.IntegerField(default=0)
    percentage_of_students_above_cutoff = models.FloatField(default=0)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_questions_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_questions_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_questions_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_questions_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam} - {self.question_label} - {self.question.question_desc if self.question else 'No Question'} - {self.max_marks} marks"
    
    class Meta:
        constraints = [
            UniqueConstraint(fields=['exam', 'question'], name='unique_exam_question'),
            UniqueConstraint(fields=['exam', 'question_label'], name='unique_exam_question_label')
        ]


class exam_question_marks_anonymous(models.Model):
    exam_question = models.ForeignKey(
        exam_questions, on_delete=models.CASCADE, related_name="exam_question_marks_anonymous_exam_question")
    student_exam_code = models.CharField(max_length=255)
    marks_scored = models.FloatField(null=True, blank=True)
    seat_no = models.CharField(max_length=255, blank=True, null=True)  # This was created to allow seat number for the student in the exam session
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_question_marks_anonymous_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_question_marks_anonymous_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_question_marks_anonymous_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_question_marks_anonymous_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam_question.question_label} - {self.exam_question.question.question_desc} - {self.student_exam_code} - {self.marks_scored} marks"
    
    class Meta:
        constraints = [
            UniqueConstraint(fields=['exam_question', 'student_exam_code'], name='unique_exam_question_student_exam_code')
        ]

class exam_total_marks_anonymous(models.Model):
    exam = models.ForeignKey(
        exams, on_delete=models.CASCADE, related_name="exam_total_marks_anonymous_exam")
    student_exam_code = models.CharField(max_length=255)
    marks_scored = models.FloatField(null=True, blank=True)
    seat_no = models.CharField(max_length=255, blank=True, null=True)  # This was created to allow seat number for the student in the exam session
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_total_marks_anonymous_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_total_marks_anonymous_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_total_marks_anonymous_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_total_marks_anonymous_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam.course} - {self.exam.exam_category} - {self.student_exam_code} - {self.marks_scored} marks"
    
    class Meta:
        constraints = [
            UniqueConstraint(fields=['exam', 'student_exam_code'], name='unique_exam_student_exam_code')
        ]
    

class student_exam_question_marks(models.Model):
    exam_question = models.ForeignKey(
        exam_questions, on_delete=models.CASCADE, related_name="student_exam_question_marks_exam_question")
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="student_exam_question_marks_student")
    marks_scored = models.FloatField(null=True, blank=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="student_exam_question_marks_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="student_exam_question_marks_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="student_exam_question_marks_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="student_exam_question_marks_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam_question.question_label} - {self.exam_question.question.question_desc} - {self.student.username} - {self.marks_scored} marks"
    

class exam_question_outcomes(models.Model):
    exam_question = models.ForeignKey(
        exam_questions, on_delete=models.CASCADE, related_name="exam_question_outcomes_exam_question")
    outcome = models.ForeignKey(
        course_outcomes, on_delete=models.CASCADE, related_name="exam_question_outcomes_outcome")
    weightage = models.FloatField(default=None, blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_question_outcomes_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_question_outcomes_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_question_outcomes_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_question_outcomes_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam_question.question_label} - {self.outcome.course_name if self.outcome else 'No Outcome'}"
    

class student_exam_question_outcome_scores(models.Model):
    exam_question_outcome = models.ForeignKey(
        exam_question_outcomes, on_delete=models.CASCADE, related_name="student_exam_quesion_outcome_scores_exam_question_outcome")
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="student_exam_quesion_outcome_scores_student")
    score = models.FloatField(null=True, blank=True)
    out_of = models.FloatField(null=True, blank=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="student_exam_quesion_outcome_scores_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="student_exam_quesion_outcome_scores_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="student_exam_quesion_outcome_scores_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="student_exam_quesion_outcome_scores_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam_question_outcome.exam_question.question_label} - {self.exam_question_outcome.outcome.course_outcome if self.exam_question_outcome.outcome else 'No Outcome'} - {self.student.username} - {self.score}"


class exam_outcomes(models.Model):
    exam = models.ForeignKey(
        exams, on_delete=models.CASCADE, related_name="exam_outcomes_exam")
    course_outcome = models.ForeignKey(
        course_outcomes, on_delete=models.CASCADE, related_name="exam_outcomes_outcome")
    weightage = models.FloatField(default=None, blank=True, null=True)
    percentage_of_students_above_cutoff = models.FloatField(default=0)
    target_percentage = models.FloatField(default=None, blank=True, null=True)
    gap_percentage = models.FloatField(default=None, blank=True, null=True)
    attainment_level_achieved = models.FloatField(default=None, blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_outcomes_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_outcomes_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_outcomes_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_outcomes_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.course_outcome.course.course_name if self.course_outcome else 'No Outcome'} - {self.course_outcome.course_outcome_no if self.course_outcome else 'No Outcome No'} - {self.course_outcome.course_outcome}"
    

class student_exam_outcome_scores(models.Model):
    exam_outcome = models.ForeignKey(
        exam_outcomes, on_delete=models.CASCADE, related_name="student_exam_outcome_scores_exam_outcome")
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="student_exam_outcome_scores_student")
    score = models.FloatField(null=True, blank=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="student_exam_outcome_scores_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="student_exam_outcome_scores_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="student_exam_outcome_scores_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="student_exam_outcome_scores_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam_outcome.course_outcome.course.course_name if self.exam_outcome.course_outcome else 'No Outcome'} - {self.exam_outcome.course_outcome.course_outcome} - {self.student.username} - {self.score}"


class question_papers(models.Model):
    qp_name = models.CharField(max_length=255)
    qp_code = models.CharField(max_length=255, unique=True)
    qp_desc = models.TextField(blank=True, null=True)
    qp_pattern = models.CharField(max_length=255, blank=True, null=True)
    qp_total_marks = models.IntegerField(blank=True, null=True)
    qp_passing_marks = models.IntegerField(blank=True, null=True)
    is_final = models.BooleanField(default=False)
    qp_pdf = models.FileField(upload_to='question_papers/', blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="question_papers_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="question_papers_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="question_papers_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="question_papers_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.qp_code} - {self.qp_name} - {self.qp_desc}"
        

class question_paper_questions(models.Model):
    question_paper = models.ForeignKey(
        question_papers, on_delete=models.CASCADE, related_name="question_paper_questions_question_paper")
    question = models.ForeignKey(
        questions_bank, on_delete=models.CASCADE, related_name="question_paper_questions_question")
    question_label = models.CharField(max_length=255)
    question_sequence = models.IntegerField(default=None, blank=True, null=True)
    max_marks = models.FloatField()
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="question_paper_questions_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="question_paper_questions_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="question_paper_questions_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="question_paper_questions_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.question_label} - {self.question.question_desc} - {self.max_marks} marks"
    

class exam_question_paper(models.Model):
    exam = models.ForeignKey(
        exams, on_delete=models.CASCADE, related_name="exam_question_paper_exam")
    question_paper = models.ForeignKey(
        question_papers, on_delete=models.CASCADE, related_name="exam_question_paper_question_paper")
    paper_selected_for_exam = models.BooleanField(default=None, blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_question_paper_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_question_paper_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_question_paper_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_question_paper_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam} - {self.question_paper.qp_code} - {self.question_paper.qp_name} - {self.question_paper.qp_desc}"


class exam_session_semester_program_course_student(models.Model):
    exam_session = models.ForeignKey(
        exam_sessions, on_delete=models.CASCADE, related_name="exam_session_semester_course_student_exam", default=None, null=True, blank=True)
    semester = models.IntegerField(blank=True, null=True)
    program = models.ForeignKey(
        program, on_delete=models.CASCADE, related_name="exam_semester_course_student_program", default=None, null=True, blank=True)
    course = models.ForeignKey(
        courses, on_delete=models.CASCADE, related_name="exam_semester_course_student_course")
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="exam_semester_course_student_student")
    course_total_marks = models.FloatField(blank=True, null=True)
    course_passing_marks = models.FloatField(blank=True, null=True)
    course_obtained_marks = models.FloatField(blank=True, null=True)
    course_grade = models.CharField(max_length=20, blank=True, null=True) #To hold TermNotGranted, Debarred, etc.
    course_grade_point = models.FloatField(blank=True, null=True)
    course_total_credit = models.FloatField(blank=True, null=True)
    course_cp_mul_gp = models.FloatField(blank=True, null=True)
    result = models.CharField(max_length=50, blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_semester_course_student_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_semester_course_student_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_semester_course_student_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_semester_course_student_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam} - {self.semester} - {self.course} - {self.student.username}"

class exam_session_student(models.Model):
    exam_session = models.ForeignKey(
        exam_sessions, on_delete=models.CASCADE, related_name="exam_session_student_exam_session")
    student = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="exam_session_student_student")
    program = models.ForeignKey(
        program, on_delete=models.SET_NULL, null=True, blank=True, related_name="exam_session_student_program")
    semester = models.IntegerField(blank=True, null=True)  # This was created to allow semester for the student in the exam session
    approval_status = models.CharField(
        max_length=50, choices=[
            ('Waiting for Approval', 'Waiting for Approval'),
            ('Not Approved', 'Not Approved'),
            ('Approved', 'Approved'),
            ('Accepted By Student', 'Accepted By Student'),
            ('Rejected By Student', 'Rejected By Student'),
            ('Getting Started', 'Getting Started')
        ], default='Getting Started')
    exam_fees_asked_to_pay = models.IntegerField(default=0, blank=True, null=True)
    exam_fees_paid = models.IntegerField(default=0, blank=True, null=True)
    exam_fees_paid_proof = models.FileField(upload_to='exam_fees_proofs/', blank=True, null=True)
    hall_ticket = models.FileField(upload_to='halltickets/', blank=True, null=True)  # This was created to allow hall ticket for the student in the exam session
    exam_form_submitted = models.BooleanField(default=False)
    exam_form_submitted_dt = models.DateField(blank=True, null=True)
    rejection_by_student_remark = models.TextField(blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    seat_no = models.CharField(max_length=255, blank=True, null=True)  # This was created to allow seat number for the student in the exam session
    hold_result = models.BooleanField(default=False)  # This was created to allow hold result for the student in the exam session
    student_council_benefit = models.BooleanField(default=False)  # This was created to allow student council benefit for the student in the exam session
    program_semester_total_marks = models.FloatField(default=None, null=True, blank=True)
    program_semester_total_passing_marks = models.FloatField(default=None, null=True, blank=True)
    program_semester_total_credit_points = models.FloatField(default=None, null=True, blank=True)
    program_semester_marks_scored = models.FloatField(default=None, null=True, blank=True)
    program_semester_grade_point = models.FloatField(default=None, null=True, blank=True)
    program_semester_cp_mul_gp = models.FloatField(default=None, null=True, blank=True)
    program_semester_sgpi = models.FloatField(default=None, null=True, blank=True)
    program_semester_result = models.CharField(max_length=50, blank=True, null=True)
    council_marks_applied = models.BooleanField(default=False)
    council_marks_remark = models.TextField(blank=True, null=True)
    condonation_applied = models.BooleanField(default=False)
    condonation_course = models.ForeignKey(courses, on_delete=models.SET_NULL, null=True, default=None, related_name="exam_session_student_condonation_course")
    condonation_exam_category = models.ForeignKey(exam_categories, on_delete=models.SET_NULL, null=True, default=None, related_name="exam_session_student_condonation_exam_category")
    condonation_marks = models.FloatField(default=0, blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_session_student_approval_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_session_student_approval_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_session_student_approval_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_session_student_approval_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.exam_session.exam_session_name} - {self.semester} - {self.student.username} - {self.approval_status}"

class program_exam_category_fees(models.Model):
    prog = models.ForeignKey(
        program, on_delete=models.CASCADE, related_name="program_exam_category_fees_program")
    exam_category = models.ForeignKey(
        exam_categories, on_delete=models.CASCADE, related_name="program_exam_category_fees_exam_category")
    fees_per_course = models.IntegerField(default=0, blank=True, null=True)
    late_fees_per_course = models.IntegerField(default=0, blank=True, null=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="program_exam_category_fees_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="program_exam_category_fees_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="program_exam_category_fees_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="program_exam_category_fees_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.prog.prog_name} - {self.exam_category.exam_cat_name} - {self.fees_per_course} - {self.late_fees_per_course}"
    
    class Meta:
        constraints = [
            UniqueConstraint(fields=['prog', 'exam_category'], name='unique_program_exam_category')
        ]


class exam_grade_structure(models.Model):
    min_marks = models.FloatField()
    max_marks = models.FloatField()
    grade = models.CharField(max_length=10)
    grade_point = models.FloatField()
    passing_grade_flag = models.BooleanField(default=False)  # This was created to flag this as a passing grade
    failing_grade_flag = models.BooleanField(default=False)  # This was created to flag this as a failing grade
    description = models.TextField(blank=True, null=True)
    program = models.ForeignKey(
        program, on_delete=models.CASCADE, related_name="exam_grade_structure_program", default=None, null=True, blank=True)
    institute = models.ForeignKey(
        institute_details, on_delete=models.SET_NULL, null=True, related_name="exam_grade_structure_institute")
    university = models.ForeignKey(
        university_details, on_delete=models.SET_NULL, null=True, related_name="exam_grade_structure_university")
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_grade_structure_created_by")
    created_dt = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, related_name="exam_grade_structure_updated_by")
    updated_dt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.grade} - {self.grade_point} - {self.min_marks} - {self.max_marks}"