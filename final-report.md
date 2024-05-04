# Team Project Phase 2 Report: Application, Registration, and Graduation System (ARG)

The Application, Registration, and Graduation System (ARG) project represents the culmination of Phase 2 efforts, where in the integration of three distinct modules developed in Phase 1 was achieved. This report outlines the process undertaken, the challenges encountered, the solutions devised, and the outcomes achieved during the implementation of the ARG system.
In Phase 1, each team member was tasked with designing and implementing a specific module: Application System (APPS), Registration System (REGS), and Advising System (ADS). Phase 2 involved the integration of these modules to deliver the final product, the ARG system. This integration aimed to seamlessly blend the functionalities of the individual modules into a cohesive, comprehensive system.

The integration process commenced with a thorough review of the specifications and functionalities of each module developed in Phase 1. Team members familiarized themselves with the intricacies of their assigned modules and collaborated to devise strategies for seamless integration.

# Key Integration Steps:

System Skeleton Integration: The initial focus was on integrating the core functionalities of each module to establish a skeletal structure of the ARG system. This involved mapping the flow of data and interactions between the modules to ensure smooth transitions and interoperability.
Workflow Analysis: A detailed analysis of the workflow outlined in the project specifications was conducted to identify potential integration points and areas requiring modifications or enhancements. Attention was paid to resolving any discrepancies or inconsistencies identified during this analysis.
Design and Implementation of New Functionality: With the core integration in place, the team proceeded to design, implement, and test new functionalities required to fulfill the project specifications. This included the development of features such as online recommendation letter submission, advising hold management, and graduation application processing.
User Interface Refinement: A critical aspect of the project involved refining the user interface to ensure a seamless and intuitive user experience. Efforts were directed towards developing an interface that facilitated easy navigation and efficient interaction with the system while adhering to role-based access controls.
Final Testing and Quality Assurance: Rigorous testing procedures were employed to validate the functionality, reliability, and performance of the ARG system. Test cases were devised to cover various usage scenarios, and thorough debugging was conducted to address any issues or anomalies encountered.

# User Roles and Authorizations:

The ARG system defines distinct user roles with specific authorizations to ensure proper access control and data security. From system administrators to applicants, each user role is delineated based on their responsibilities and privileges within the system.

# Alumni Table:
The Alumni table stores information about former students who have graduated, including their university ID, year of graduation, program, major, and GPA.
Each attribute directly relates to alumni data, such as their graduation details and academic achievements.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the university ID.
Therefore, the Alumni table conforms to the third normal form (3NF), ensuring efficient storage of alumni data without redundancy.

# Course_Taken Table:
The Course_Taken table records data about courses completed by students, including the course department, number, title, credits, semester taken, and grade.
Each attribute directly relates to the course data and the student's academic record.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the combination of the course department and number.
Thus, the Course_Taken table adheres to the third normal form (3NF), facilitating accurate storage and retrieval of student course data.

# Thesis Table:
The Thesis table stores information about theses submitted by students, including the form ID, thesis text, and the university ID of the student.
Each attribute directly relates to the thesis submission data and the associated student.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the form ID and university ID.
Consequently, the Thesis table is in the third normal form (3NF), ensuring efficient storage and retrieval of thesis-related information.

# Forms Table:
The Forms table captures details about various forms submitted by students, including the form ID, submitted university ID, and approval status.
Each attribute directly pertains to the form submission data and its status.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the form ID and submitted university ID.
As a result, the Forms table adheres to the third normal form (3NF), facilitating streamlined management of form submissions.

# Graduation_Application Table:
The Graduation_Application table records data related to graduation applications submitted by students, including the form ID, submitted university ID, and approval status.
Each attribute directly relates to the graduation application data and its status.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the form ID and submitted university ID.
Hence, the Graduation_Application table conforms to the third normal form (3NF), ensuring efficient storage and retrieval of graduation application information.

# Forms_Classes Table:
The Forms_Classes table establishes a relationship between submitted forms and the classes associated with them, including the form ID, university ID, department, and course number.
Each attribute directly pertains to the association between forms and classes.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the form ID, university ID, department, and course number.
Thus, the Forms_Classes table maintains the third normal form (3NF), ensuring efficient storage of form-class associations without redundancy.

# Program Table:
The Program table outlines the requirements and details of academic programs, including the program ID, field, degree type, minimum GPA, credit hours, and other criteria.
Each attribute directly relates to the program's specifications and requirements.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the program ID.
Consequently, the Program table adheres to the third normal form (3NF), facilitating accurate storage of program information without redundancy.

# MS_Requirements Table:
The MS_Requirements table specifies the requirements for Master's degree programs, including the minimum GPA, credit hours, courses outside the field, and grades below a certain level.
Each attribute directly pertains to the requirements for Master's degree programs.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the minimum GPA.
Therefore, the MS_Requirements table conforms to the third normal form (3NF), ensuring efficient storage of program requirements.

# MS_Required_Courses Table:
The MS_Required_Courses table lists the courses required for Master's degree programs, including the department, course number, title, and credits.
Each attribute directly relates to the required courses for Master's degree programs.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the combination of department and course number.
Hence, the MS_Required_Courses table maintains the third normal form (3NF), facilitating accurate storage of required course data.

# PhD_Requirements Table:
The PhD_Requirements table outlines the requirements for Doctoral degree programs, including the minimum GPA, credit hours, credits in the field, grades below a certain level, and thesis defense status.
Each attribute directly pertains to the requirements for Doctoral degree programs.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the minimum GPA.
Thus, the PhD_Requirements table adheres to the third normal form (3NF), ensuring efficient storage of program requirements without redundancy.

# PhD_Required_Courses Table:
The PhD_Required_Courses table enumerates the courses required for Doctoral degree programs, including the department, course number, title, and credits.
Each attribute directly relates to the required courses for Doctoral degree programs.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the combination of department and course number.
Consequently, the PhD_Required_Courses table maintains the third normal form (3NF), facilitating accurate storage of required course data.

# Application Table:
The Application table records details of applications submitted by users, including unique application IDs, user IDs, application status, decision, and timestamp.
Each attribute directly relates to the details of the application process.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the unique application ID.
Therefore, the Application table conforms to the third normal form (3NF), ensuring efficient storage of application data without redundancy.

# Transcript Table:
The Transcript table tracks the status of transcripts submitted by users, including unique transcript IDs, user IDs, and transcript status.
Each attribute directly pertains to the details of transcript submissions.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the unique transcript ID.
Hence, the Transcript table maintains the third normal form (3NF), facilitating accurate storage of transcript data.

# RecommendationLetter Table:
The RecommendationLetter table stores information about recommendation letters provided by users, including unique letter IDs, user IDs, recommender names, and recommender emails.
Each attribute directly relates to the details of recommendation letters.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the unique letter ID.
Thus, the RecommendationLetter table adheres to the third normal form (3NF), ensuring efficient storage of recommendation letter data without redundancy.

# ReviewForm Table:
The ReviewForm table contains details of review forms submitted by reviewers, including unique review IDs, reviewer IDs, user IDs, final decisions, comments, and recommended advisors.
Each attribute directly pertains to the details of review forms.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the unique review ID.
Therefore, the ReviewForm table conforms to the third normal form (3NF), facilitating accurate storage of review form data.

# Schedule Table:
The Schedule table records details of course schedules, including the course department, course number, schedule day, start time, end time, instructor ID, room, room capacity, semester, and year.
Each attribute directly relates to the scheduling details of courses.
There are no transitive or partial dependencies observed within the table. Each attribute is functionally dependent on the composite key consisting of course department, course number, semester, and year.
Hence, the Schedule table maintains the third normal form (3NF), ensuring efficient storage of course schedule data without redundancy.

# Enrollment Table:
The Enrollment table tracks enrollments of students in courses, including student user IDs, course registration numbers (CRNs), and grades.
Each attribute directly pertains to the enrollment details of students in courses.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the composite key consisting of student user ID and course CRN.
Thus, the Enrollment table adheres to the third normal form (3NF), facilitating accurate storage of enrollment data.

# User Table:
The User table stores information about users, including their unique user IDs, email addresses, usernames, passwords, first names, last names, dates of birth, addresses, and roles.
Each attribute directly relates to user details, such as identification, authentication, personal information, and role designation.
No transitive or partial dependencies exist within the table. Each attribute is functionally dependent on the user ID.
Therefore, the User table conforms to the third normal form (3NF), ensuring efficient storage of user data without redundancy.

# Student Table:
The Student table contains data regarding students, including their unique university IDs, associated user IDs, advisor IDs, program enrollments, majors, GPAs, and clearance statuses.
Each attribute pertains to student-specific information, such as identification, academic progress, and program details.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the university ID.
Thus, the Student table satisfies the third normal form (3NF), facilitating accurate storage of student-related data.

# Course Table:
The Course table records details of academic courses, including department codes, course numbers, titles, and credit hours.
Each attribute directly relates to course information, such as identification, title, and credit hours.
No transitive or partial dependencies exist within the table. Each attribute is functionally dependent on the composite key consisting of the department code and course number.
Hence, the Course table adheres to the third normal form (3NF), enabling efficient storage of course data without redundancy.

# Prerequisite Table:
The Prerequisite table stores prerequisites for courses, including course department codes, course numbers, prerequisite department codes, and prerequisite course numbers.
Each attribute pertains to prerequisite relationships between courses.
No transitive or partial dependencies are present within the table. Each attribute is functionally dependent on the composite key consisting of the course department code and course number.
Therefore, the Prerequisite table conforms to the third normal form (3NF), facilitating accurate storage of prerequisite data.

# Database Schema Analysis: 
The database schema was thoroughly analyzed to ensure its adherence to the principles of normalization, particularly the third normal form (3NF). This analysis is pivotal for maintaining data integrity, minimizing redundancy, and facilitating efficient data retrieval and manipulation.

# Work Breakdown

The project's breakdown comprised four main phases: group design, individual implementation, group testing, and individual debugging. In the group design phase, we aimed for consensus on the project's overarching goal, engaging in thorough discussions and rationale sharing to determine our implementation strategies for specific features. Individual implementation allocated time for each team member to develop the core functionalities and establish the foundational codebase for their designated tasks (Applicant vs Faculty). Throughout this phase, regular check-ins ensured alignment with our predetermined roadmap, facilitating progress tracking and addressing any hurdles or design queries. Group testing enabled us to simulate the anticipated workflow, fostering dynamic discussions and raising pertinent questions about implementation choices. Finally, individual debugging provided an opportunity for each team member to delve into their peers' code, gaining a comprehensive understanding of every project component and rectifying any identified shortcomings.

# Design Justification

Our first integration part was creating an 'SQL connector' python file for our AWS database. We connected to our AWS databse through python because it allowed us to code out our queries and run all of them through the MYSQL Connecter in python. When integrating our tables, we found that most of our tables were unique and would not need changing with the exception the user and student table. Most of the work was changing our variables names to match one antoher, dropping any unnecessary columns and makign sure foreign keys were properly referencing tables.

Before attemping to connect our three phase 1 projects together, we looked at the codebase for each project and chose one 'main' project that we would integrate to. That is to say, we would merge our code with the 'main' projects code of which we found the easiest to do and of which we thought would benefit us the most in the long-term. The project we ended up decided was the APPS codebase. We justified our choice behind two main reasons. The lesser important reason was CSS and styling. We found that the APPS project had the most organized CSS files (and the most visually appealing styles), so we chose make the CSS style choices from that project our uniformed look. Our second and more important reason was how the project had been set up. The APPs project had a main python file, like the other two projects, but also included a functions python file which includes various functions, most of which were SQL queries that returned dictionaries. We saw this and realized that this functions file could be very helpful not just for readability, but in the sense of reusability. In the other two projects, ADS and REGS, the logic for queries and other functionalities was simply written into the routes. Since APPs already had a functions file with various useful functions, we decided to expand on it by adding functions required for ADS and REGS. Some information such as grabbing a list of all graduate students, a list of applicants, or other queries could now be gathered with a simple function call. Instead of having to rewrite similar code from the 3 seperate projects, we could have a single function that did the same thing. 

When it came to integrating our project, the core functions of the APPS code did not need much changing becauase we decided to center our integration around that project. Our next step was to make an accepted applicant a student. To do this, we had SQL queries that would change the role, assign an advisors, mark and application as accepted, etc. Now, we had clear path from an applicant to a student. Users with the role of a student would have to register for classes and could graduate upon meeting graduation requirements. REGS and ADS had to work my closely since there were numerous interactions we would have to code between users. For example, a student would need to submit a Form 1, get it approved by an advisor, register for classes, get assigned a grade by an instructor or graduate secretary, and finally graduate via the graduate secretary. The pathway to graduation relied on both REGs and ADS roles to work together. This part of the project was the more challenging section because we had to merge routes, specifically, student and graduate secretary routes. It required a lot of changing variable names as well as removing redundant code. After successfully getting the student and graduate secretary routes, all we had to do was add the instructor and advisor roles. This was less challenging because advisors from ADS didn't really interact with REGS or APPS and instructors only interacted with REGS code. The only integration part was getting infomation from queries and displaying the information on HTML files. For example, even though an advisor didn't need to interact with an instructor, it was still helpful for an advisor to see which instructor taught a course for their advisee. Queries such as this were easy to implement due to the functions file we had. 

The final part of our integration was making sure a student could successfully start as a user, register, apply to become an applicant, get accepted, become a student, submit a form 1, register for classes, and graduate. As we tested this, we came across errors numerous times. Sometimes it was python errors, other times it was HTML errors. Ultimately, we were able to have a user go through the entire system successfully. After that, we began to add the CSS files so that our project would look uniformed. All that was left was testing for edge cases, other unexpected errors, and adding extra features.

# Extra Features

**Email System**: We added an email system for both recommendation letters and transcripts. Emails were sent to recommenders with a special code (unique for each applicant) that the recommender would put in the subject with their recommendation. A graduate secretary would hit a refresh button and any recommendations would automatically be saved into our AWS database. Transcripts could be sent as PDF files and the system would download the PDF file into a folder in
/static/transcripts. The transcript would be marked as received and could be viewed by users with the correct roles. The system email is amzgwu@gmail.com
**File Upload System**: An alternative to email transcripts was to upload them when creating your application. A typical "Upload File" button was put on the application and users could upload a PDF file (other file formats result in the file not being saved). The PDF file is saved to /static/transcripts and could be viewed and was marked as received.
**Registrar**: A registrar role was added that could add and remove classes. Already exisiting classes with the same day, time, semester and year were not allowed to be created. 


# Ahmed Mkhaitratt,
Along with my groupmates, we derived a database schema using ER Diagrams, sqlite implementation, and manual testing. matching the three project together, Collaborating with my team members, we meticulously crafted the structure of the database, laying the groundwork for subsequent phases. my most interesting part was the uploads of files in the application side.

# Zaid Abu-Abbas
Overall this was a group project so we all worked off of each other 's code and ideas. We had meetings daily  where we would discuss our tasks and how we could improve on features that were already implmented through each of out parts. The most challenging part of the whole phase two was ensuring when I were to change something that I didn't work on and wasn't as familiar with I didn't bug anything out and of course working back from that was even more of a challenge. Other than minor challenges I really enjoyed working with this group due to the simple fact it was something new and I was able to see how diffrent people diffrent approaches to solve inconviences. 


# Malik Gomez
I worked on creating the email and upload system for the application side (as an extra feature), creating the uniform AWS database python file, and part of the integration between ADS and REGS. More specifically, the graduate secretary portion. 


# Contributions:

Overall Design: I contributed to the Database, Functions, Routes, Navigation, Page Layout, and CSS.
Database: I was involved in the Design, Implementation for SQLite, and Testing.
Application Development: I worked on the transcript uploads for the application, 
search for applicant using their last name or st nmber, update applicant personal info, update user info and generate grad applicant list, function for gen admitted student list and generate stats, function gen current stu list, alumni list and grad stu list. Save/Restore Functionality.
HTML: I implemented various checks in all HTMLs in order to display different pieces of information to different users, this allowed our final product to be responsive, concise and functional.
Commenting : We kept the python (main.py and functions.py) readible and easy to follow and comments above routes to summarize the logic of our routes.

# Conclusion:

The successful integration of the Application, Registration, and Advising modules into the ARG system represents a significant milestone in the project lifecycle. Through meticulous planning, collaborative effort, and diligent execution, the team has delivered a robust, feature-rich system that meets the requirements and expectations outlined by the client.





# Images

![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(653).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(654).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(655).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(656).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(657).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(658).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(659).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(660).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(661).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(662).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(663).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(664).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(665).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(666).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(667).png)
![Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Screenshot(668).png)


# DIAGRAM!

[Alt text](/project-phase-2-for-realz-this-time-amz/report_images/Merged_document.png)