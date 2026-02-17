# Live Assessment Module (Prototype)

A Django-based module designed to conduct live, synchronized exams within an ERP environment.
Currently integrated with `core_erp` models for demonstration purposes.

## Key Features Implemented

1.  **Bulk Question Import:**
    * Parses text files in **Aiken Format** (Standard MCQ).
    * Automatically populates the `Questions Bank` and `Question MetaData` (JSON) tables.

2.  **Live Exam Session Engine:**
    * **Lobby System:** Students join via a unique 6-digit PIN.
    * **Synchronized Start:** Students are held in a "Waiting Room" until the Professor triggers the exam.
    * **State Management:** Real-time status updates (LOBBY -> LIVE -> ENDED).

3.  **Exam Interface:**
    * Questions are served sequentially.
    * Student answers are saved to the database immediately upon clicking "Next".

## Setup Instructions

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/JaiBhatia0201/LMS_Exam_Module.git
    ```

2.  **Create & Activate Virtual Environment:**
    ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install django
    ```

4.  **Database Setup:**
    ```bash
    python manage.py makemigrations core_erp
    python manage.py makemigrations live_assessment
    python manage.py migrate
    ```

5.  **Create Superuser (Admin Access):**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run Server:**
    ```bash
    python manage.py runserver
    ```

## Usage / Testing Flow

1.  **Import Questions:** Go to `/import-questions/` and upload a sample `.txt` file.
2.  **Create Session:** Go to Admin Panel -> Live Exam Sessions -> Create a session (linked to an Exam).
3.  **Professor Dashboard:** Go to `/dashboard/<session_id>/`.
4.  **Student Join:** Go to `/join/` and enter the PIN.

## Architecture Note
This module currently mocks the `core_erp` dependencies (Course, Exam, User) to function independently for testing. Future iterations will expose API endpoints for loose coupling with the main University ERP.