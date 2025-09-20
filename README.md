FullStack College Dashboard (ARG System)

This project implements an integrated Application, Registration, and Advising (ARG) system designed for managing the full student lifecycle — from graduate program applications to course registration, advising, and graduation clearance.

The system was developed using Python and MySQL (Amazon RDS) and is structured to reflect real-world workflows for academic departments.

🚀 Features

Application Management

Students can submit applications, upload transcripts, and request recommendation letters.

Faculty reviewers submit evaluations, and admissions decisions are recorded in the system.

Applicants can track the status of their admission in real time.

Student Registration

Once admitted and matriculated, students can register for courses.

The system enforces an advising hold for first-time registration, requiring advisor approval before enrollment.

Faculty instructors can manage course rosters and assign grades.

Advising & Graduation

Advisors can review transcripts, lift advising holds, and manage student progress.

Students submit and update Form 1 for degree requirements.

Graduation applications are processed automatically, with clearance workflows for the Graduate Secretary.

Alumni Services

Graduated students retain access to transcripts and can update personal details.

🧑‍💻 Roles & Permissions

Graduate Secretary (GS) – manages applicants, matriculation, and graduation clearance.

Faculty Reviewers / CAC – evaluate applications and make admission decisions.

Advisors – review transcripts, lift advising holds, and approve course plans.

Instructors – manage courses, rosters, and grading.

Students (Applicants, Current, Alumni) – apply, register, track progress, and view transcripts.

(Optional) Registrar – create course schedules and manage class capacity.

📊 Reports & Queries

The system provides dynamic reporting capabilities, including:

Applicant and admission statistics by semester/program.

Lists of admitted, current, graduating, and alumni students.

Faculty advising and teaching rosters.

Student transcripts (courses, credits, GPA).

Advisor assignments and updates.

🖥️ Tech Stack

Backend: Python

Database: MySQL (Amazon RDS)

Architecture: Modular integration of Application, Registration, and Advising subsystems

UI: Role-specific web interfaces with seamless navigation

🔍 Testing & Validation

Populated with sample cases for applications, course registration, and advising workflows.

Verified against Phase 1 feedback and enhanced for Phase 2 requirements.

Includes additional features (bells and whistles) like online transcript submission and advising-hold enforcement.

📌 Notes

This project was built as a full integration system — moving beyond three separate modules to deliver a single, seamless academic dashboard. It demonstrates both backend system design and front-end workflow usability.
