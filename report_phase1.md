# Phase I Report

## Entity-Relation Diagram

![ER Diagram](er_diamgram.png)

## DB Organization
Data Tables:
1) Courses Table
    - Stores information about courses offered, including department, course number, title, and credit hours.
2) Prereq Table
    - Represents prerequisite relationships between courses. Each record indicates that a course (course_dep, course_num) has a prerequisite course (prereq_dep, prereq_num).
3) Schedule
    - Manages course schedules, including details such as schedule day, start time, end time, instructor, room, and capacity. Each record represents a scheduled offering of a course for a specific semester and year.
4) User
    - Stores information about system users, including their name, date of birth, address, email, password, and role (e.g., Admin, Instructor, GradSecretary, Student).
5) Student
    - Contains additional information specific to students, such as their program (Master's or PhD) and major.
6) Enrollment
    - Tracks course enrollments for students, including the course reference number (CRN) and the grade received.

Normalization Levels:
- First Normal Form (1NF):
    * All attributes contain atomic values.
    * Each table has a primary key to uniquely identify each record.

- Second Normal Form (2NF):
    * All non-key attributes are fully functional dependent on the primary key.
    * No partial dependencies exist.

- Third Normal Form (3NF):
    * There are no transitive dependencies between non-key attributes.
    * All non-key attributes are functionally dependent only on the primary key.

## Testing

Testing Approach:
- Manual Tests:
1) User Interface Testing: Through manual testing, we ensured that all features and functionalities were accessible and functioning correctly within the user interface.
2) Role-Based Testing: We verified that users with different roles were able to access the appropriate features and data based on their permissions.
3) Use Case Scenarios: We executed various use case scenarios, such as user creation, course enrollment, and grade submission, to validate end-to-end functionality.
4) Cross-Browser Testing: We tested the system across multiple web browsers and devices to ensure compatibility and responsiveness.

