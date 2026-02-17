import re
from core_erp.models import questions_bank, question_types, courses, User
from .models import QuestionMetaData

def parse_aiken_file(file_path, course_id, creator_user):
    """
    Parses a text file in Aiken format and saves questions to the DB
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    questions_added = 0
    current_question_text = []
    options = []

    # Get or Create a dummy question type (e.g., 'MCQ')
    q_type_obj, _ = question_types.objects.get_or_create(question_type_name="Multiple Choice")
    course_obj = courses.objects.get(id=course_id)

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Check for the ANSWER line (e.g., "ANSWER: A")
        if line.startswith("ANSWER:"):
            correct_option_letter = line.split(":")[1].strip()

            # 1. Save to Core ERP
            # We join the text lines to form the question body
            full_question_text = " ".join(current_question_text)

            new_q = questions_bank.objects.create(
                course=course_obj,
                question_desc=full_question_text,
                question_type=q_type_obj,
                created_by=creator_user,
                bl_level=1 # Default Bloom's Level
            )

            # 2. Save to Live Assessment (The Moodle Part)
            # Logic to find which index corresponds to "A", "B", etc.
            correct_idx = ord(correct_option_letter) - 65 # 'A' is 65
            if 0 <= correct_idx < len(options):
                correct_value = options[correct_idx]
            else:
                correct_value = "Unknown"

            QuestionMetaData.objects.create(
                parent_question=new_q,
                type_discriminator='MCQ',
                data={
                    "options": options,
                    "correct_option": correct_value
                }
            )

            # Reset for next question
            questions_added += 1
            currect_question_text = []
            options = []
        
        # Check for Options (A. Answer)
        elif re.match(r'^[A-E]\.', line):
            # Remove "A. " from the start
            option_text = re.sub(r'^[A-E]\.\s*', '', line)
            options.append(option_text)

        # It's part of the question text
        else:
            current_question_text.append(line)
    
    return questions_added