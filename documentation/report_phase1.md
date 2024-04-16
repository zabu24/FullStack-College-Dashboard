# Phase I Report

## Entity-Relation Diagram

> Please provide an ER diagram for your DB organization.
[ER Diagram](ER_Diagram.png)

## DB Organization

> Please provide documentation for your chosen data-base schema, including a discussion of the normalization levels.

<br>

### Key Design Choices:

[Key Design Choices: Are-we-cooked](keydesign.pdf)
<br>

[Templates Flow](templateflow.png)

### User Table:

> Brief Description: The user table holds the necessary information for ALL users who access the APPS website.

`userid (Primary Key)` - An integer which auto increments upon the addition of a new entry (unique for every user)

`email` - a varchar with a max length of 50 characters and cannot be null

`username` - a varchar with a max length of 50 characters and cannot be null

`password`- a varchar with a max length of 50 characters and cannot be null

`role` - text which is confined to the set of the following roles [applicant, admin, reviewer, user]. The default role for each entry is "user". Thus it is required that users who hold the roles admin and reviewer need to be manually enters into the database (realistically by other administration), however we simulate this by hard-coding in these entries with pre-determined credentials. 

<br>

### Application Table:

>Brief Description: The application table holds the necessary information for each application. Some attributes are allowed to be NULL due to the necessary save functionality, thus depending on the state of the application form during a save.

`applicationid (Primary Key)` - An integer which auto increments upon the addition of a new entry (unique for every user)

`userid (Primary Key)` - an int which correlates to the userid of the user who created the application

`status` - text which details the status of the application. Confined to the set of following statuses [application incomplete, application complete and under review,decision, NULL]. The default is NULL.

`decision` - text which details the current decision made on the application. Confined to the set of following decisions [admit, admit with aid, reject, undecided, NULL] The default is NULL.

`name` - a varchar with a max length of 255 characters

`address` - a varchar with a max length of 255 characters

`ssn (Primary Key)` - a varchar with a max length of 9 characters

`phonenumber` - a varchar with a max length of 15 characters

`degreesought` - text which details the desired degree of the applicant. Confined to the set of following decisions ['MS','PHD', NULL] The default is NULL.

`areas of interest` - varchar 255, contains any information of interested fields

`priordegrees` - a text which details the greatest prior degree achieved by the applicant. (e.g. if they have a BS, the value will be 'BS', however if they have a MS, the value will be 'MS'). Confined to the set of following decisions ['BS','MS', NULL] The default is NULL.

`greverbal` - int of length 3 which details gre-verbal score

`grequantative` - int of length 3 which details gre-quantative score

`greyearofexam` - varchar length 4, contains the year the gre verbal and quantitative was taken

`greadvancedscore` - varchar 3 , 1-120 int value (using a python check), can be null

`greadvancedsubject` - varchar 255 , nullable, subject for the gre advanced score.A

`priorwork` - varchar of max length 255 which details an applicants prior work experience

`uid (Primary Key)` -  integer, can accept any size, however, it can only be inputted with a randomly generated 8 digit number.

`semester` - varchar 10, however since the selection is a button it can only contain the value Fall or Spring

`year` - varchar 4, once again like semester, only a button can be pressed for the year limited to the year 2025 

A foreign key is mapped from the userid in APPLICATION to the userid in the USER tbale

<br>

### Been Reviewed Table:

`reviewerid` - integer, correlates to a userid of a reviewer

`reviewid` - integer, correlates to the application id of an application

A foreign key is mapped from reviewerid to userid in user table
A foreign key is mapped from reviewid to applicationid in application table

<br>

### Prior Degree Table:

>Brief Description: The Prior Degrees table stores individual entries for any prior degrees which an applicant may hay (generally a max of 2 (BS and MS)). Similar to the application table, some of the attributes are allowed to be NULL due to the save feature. One user may have a max of 2 prior degree entries.

`applicationid` - an int which correlates to the application submitted by the user

`userid (Composite key 1 of 2)` - an int which correlates the user which holds the entered degree

`degree_type (Composite key 2 of 2)` - text which details the type of degree held by the user. Confined to the set of following decisions ['BS','MS', NULL] The default is NULL.

`year` - varchar with max length of 4. Details the year the specified degree was obtained.

`gpa` - varchar with max length if 4. Details the gpa for the specfied degree obtained.

`school` - varchar with max length of 255. Details the school at which the specified degree was obtained. 

`major` - varchar 100 the contains information about a applicants major of choice 

A foreign key is mapped from user in PRIORDEGREES to userid in USER<br>
A foregin key is mapped from applicationid in PRIORDEGREES to applicationid in APPLICATION<br>
A Composite Key of (userid, degree_type) is used in PRIOR DEGREES<br>

<br>

### Recommendation Letter Table:

>Brief Description: The Recommendation Letter table stores the individual recommendation letters recieved by the school from each applicant. 

`letterid` (Primary Key) = an integer which auto increments upon entry. distinguishes letters.

`userid` = an int which corresponds to the user for which the letter was written. not null.

`recname` = a varchar with a max length of 100. name of the recommendation author.

`recemail` - a varchar with a max length of 100. email of the recommendation author.

`rec_letter` - a varchar with a max length of 255. contains the message written by the recommendation letter author.

A foreign key is mapped from userid in RECOMMENDATIONLETTER to userid in USER

<br>

### Transcript Table:

>Brief Description: The Transcript table contains information about the transcript obtained by the reciving school from the applicant. A file is not stored.

`transcriptid (Priary Key)` - an integer which auto increments upon insertion of new entry. distinguishes between different transcripts. Not Null.

`userid` - an int which corresponds to the user who submitted the transcript

`transcriptstatus` - text which details the status of the specified transcript. Confined to the set of following decisions ['received', 'not received'] The default is 'not recieved'.

foreign key transc
si di tpi

<br>

### Review Form Table:

>Brief Description: The Review Form table stores all information pertaining to the review form completed by the reviewers.


`reviewid (Priimary Key)` - integer which auto increments upon entry. distinguishes review forms.

`reviewerid` - varchar with max length of 255. Details the userid of the reviewer who completed the review form.

`userid` - int. not null.

`finaldecision` - text which details what the reviewer's final decision was for a specific application. Confined to the set of following decisions ['reject', 'borderline admit', 'admit without aid', 'admit with aid','undecided'] The default is 'undecided'. Not null.

`comments` - varchar with a maximum length of 255. Details the reviewer's comments about a specific application. Not Null.

`recommendedadvisor` - varchar with a max length of 100. Details the recommended advisor as decided by the reviewer. Not Null.

A foreign key is mapped from userid in REVIEWFORM to userid in USER<br>
A foreign key is mapped from reviewerid in REVIEWFORM to userid in USER<br>
A foreign key is mapped from reviewid in REVIEWFORM to applicationid in APPLICATION<br>

### Normalization Discussion:
All of our tables satisfy 1NF, and 2NF, however not all satisfy 3NF. Starting with 1NF we can observe the tables ensure that all attributes are atomic and contain no groupings. 2NF is possible given the use of composite keys which ensure other attributes cannot uniquely identify a specific query.

## Testing

> Please detail and document how you test the system. Separately document any unit tests, and manual tests.

`SQL` - Before the implementation of any SQL queries, we made sure to test the output from our database using direct queries. This allowed us to ensure the output given by the database was aligned with the results we were expecting and provided the correct data for the needed application.

`Input Text` - A series of tests were created in order to ensure the text passed into python.

`Methods` - Multiple print tests were done with each method to make sure it returns the right output.

`General Use Case` - A series of workflow test runs were conducted in order to ensure the functionality expected from this component of the database system was up to the standards of the given specifications.


## Assumptions:
- All users begin with the `user` role upon registration. This remains true until an application is `saved` at which point they are further known as an `applicant` to the system. 


- This system uses `userid's` which are automatically incremented as user accounts are *created*, this is different from the `university id (UID)` which is an 8-digit unique integer randomly generated when a user *becomes an applicant*. A majority of the functionality within this system relies on the userid as opposed to the uid. 

- The table `been_reviewed` allows for a single application to maintain connection to multiple review forms filled out by unique reviewers. 

## Missing Functionality
> Measurements of workload are relative to time-spent as opposed to difficulty

- `Recommendation Letter Implementation`: We were not able to implement an external method of submitting recommendation letters to the application system. However, we are prepared to make a shift towards allowing this functionality by supporting multiple recommendation letters for each application via an adjustment to our database. Our current database design accounts for a one-to-one relationship between applications and rec letters; this can be adjusted to accommodate a one-to-many relationship by incorporating a new table (similar to our been_reviewed table) to keep track of individual recommendation letters for each application. (Workload = High; Design, Implementation, Testing)

- `Viewing The Review Form of An Applicant Post-Decision`: We were unable to fully implement access to post-decision review forms by the authorized faculty members. Moving forward, this would simply include an adjustment to flask and html to fully implement this feature. (Workload = Medium; Implementation, Testing)

- `Transcripts`: Proper transcripts were not generated for this Phase, instead a generic pdf was used for all prospective applicants. Moving forward this may include many different approaches which would need further discussion to align the design with the opinions of the team. Generally speaking, a completed version of a generically formatted transcript (including information pertaining to the users in the database)  would suffice. (Workload = Medium; Design, Implementation, Testing) 


## Work Breakdown


The overall work breakdown for this project involved four core phases: `group design, individual implementation, group testing, individual debugging`. During group design we made sure there was a consensus on the overall goal for our project. This is when we took the time to discuss, provide reasoning, and come to conclusions about how we would go about implementing specific features. Individual implementation provided time for each of us to work on the core functionality and foundational codebase for our given portions of the design (Applicant vs Faculty). Along the way we made sure to check in with each other about progress, road blocks, and design questions to ensure we were staying in line with our previously determined roadmap. Group testing allowed us to simulate the required workflow and provide insightful questions about certain implementation decisions through passionate discussions. Finally, individual debugging allowed each of us to work with our groupmates code to fully understand each component of the project and correct for any deficencies.  

`Gustavo Londono` - Along with my groupmates, we derived a database schema using ER Diagrams, sqlite implementation, and manual testing. I worked on a large portion of the "helper functions" (in functions.py) giving the web framework direct and reliable access to the database. I worked on the system which allowed for independent applications to receive mulitple review form submissions from faculty reviewers. With Aaron Guo, we began a process involving a series of corrective debugging phases in order to ensure complete functionality was acquired, especially when paired with other data from the system. This also included the design, implementation, and testing of new database schema to maintain review form data. I transferred a database previously created in sqlite to an AWS RDS server (MySQL), while ensuring all necessary database properties were maintained. I created admin functionality allowing authorized users to view, edit, delete, and add users within the database. This also included the ability to return review form access back to reviewers for resubmission should they request it. I assembled HTML documents relating to faculty in order to display info needed for each portion of the workflow. I coordinated closely with Aaron to develop a reliable save/restore system used for a seamless application user experience utilizing database interactions. I also assisted in debugging the user-side (application, recommendation letter, home) to ensure functionality was within the required specification. Considerable time was spent alongside Aaron reducing the amount of clutter in the code base to improve readability and eventual integration. Finally, I worked on database documentation and other portions of the report_phase1 document. 

### Contributions:
- Overall Design - I contributed to high level design, functional implementation, debugging, page layout (HTML), database , flask routes, chat bot configuration, and documentation
- Database: Design, implementation, migration, and testing
- Functional Implementation: I worked on the creation, testing and fixing of flask routes and most "helper functions"
- Debugging of application: created new functions, fixed existing ones, and dicussed ways in which overall improvements could be made
- Debugging: provided fixes to bugs across the span of the project (HTML, Python, SQL)
- Admin Functionality: created functional frontend (HTML) and backend (Python/SQL) solutions providing reliable and consistent information to users
- Page Layout (HTML): primarily associated with the faculty portion (dashboards, admin tools, and student info)
- Database Migration: I completed the migration of the database to the AWS RDS service independently.
- Review form: I designed the review portion of the database with Aaron and implemented functionality as a part of my focus on the faculty 
- Documentation: I wrote a majority of our database documentation, ER diagram and contributed to several other portions of the report
- Gemini API (Configuration): I only worked on the configuration of the bot relating to parameters such as (max_output_tokens, temperature, top_p, and top_k)

`Aaron Guo` - My contributions to the Database APPS project were various and integral to its successful completion. I took a lead on the frontend development, crafting the CSS and HTML for the Login to User to Application side of the project. My responsibilities included the interaction between HTML and Flask, with data retrieval and processing but addition of helper functions and logic aswell. I was instrumental in creating the initial application, save functionality and conducted a majority of checks in the application, ensuring the seamless processing of data into the database alongside Gustavo. Gustavo and I engaged in extensive discussions about the functional part of the project, brainstorming new ideas and designs, and debugging each other’s code. We supplemented each other’s work by adding new code where it was originally lacking, which was the collaborative approach that was pivotal to the project’s success. As the project neared completion my focus shifted to debugging and fixing numerous issues on many roles in the faculty. These stemmed from inconsistent SQL queries, inaccurate implementation of variables, and other changes that were crucial for a clean, consistent, and presentable final product.
Besides the application, I designed, implemented and linked the Review form with the rest of the code, including how different roles will have different persepctives of the application, reviewform and other relavent student information in student info.

### Contributions:
- Overall Design: I contributed to the Database, Functions, Routes, Navigation, Page Layout, and CSS.
- Database: I was involved in the Design, Implementation for SQLite, and Testing.
- Application Development: I worked on the Application, Login, Signup, User and Applicant related functions.
- Save/Restore Functionality
- Application Checks : A majority of the checks were added by me, to ensure the quality of the data in our database.
- Frontend Development: I developed the Login -> Application side HTML and CSS.
- Gemini API: I did a majority of  the Design, Implementation, History, Training and Display of the chatbot.
- Review Form: I worked on the Design, Logic, HTML Flask interaction and Submission.
- Debugging of Faculty: I added new functions, changed existing ones, and discussed possible approaches and optimization.
- Documentation: I made touchups and provided an overview of the templates flowchart, creating our documentation of key design choices, and updated DB organization within the documentation.
- HTML: I implemented various checks in all HTMLs in order to display different pieces of information to different users, this allowed our final product to be responsive, concise and functional.
- Commenting : We made the python (main.py and functions.py) readible and easy to follow using docstrings for functions, and comments above routes to summarize the logic of our routes. 

`Ahmed Mkhaitratt` my contributions to the Database APPS project with my groupmates were various starting with the design and implementation of the project's database structure. schema design, data modeling, and ensuring the integrity and efficiency of database operations. In the backend i contributed to the creation, testing, and fixing of Flask routes, and some functionality of (functions.py). alongside in the front-end i worked on some implementation of html files. To the testing part were i helped identifying and rectifying bugs across multiple components of the project, including HTML, Python, and SQL, thereby improving the overall quality and reliability of the application.

### contributions:

- Database Design and Implementation:
the design and implementation of the project's database structure.
Contributed to schema design, data modeling, and optimization of database operations.
Ensured integrity and efficiency of database operations, laying a solid foundation for the project's functionality.
- Backend Development:
Played a role testing, and debugging Flask routes.
Contributed to refining functionality in functions.py, enhancing backend features.
- Frontend Implementation:
Implemented HTML files for intuitive and visually interfaces.
Ensured seamless user experience through attention to detail.
- Testing and Bug Rectification:
identifing and rectified bugs across multiple project components.
Proactively troubleshooted issues in HTML templates, Python scripts, and SQL queries.
- Collaboration and Teamwork:
collaborative discussions with team members by meetings thru discord and working on live coding.
a positive working environment, enabling effective problem-solving and project progression.