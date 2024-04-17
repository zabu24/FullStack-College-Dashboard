
--ALL TABLES HERE ARE FROM ADS AND UNCHANGED--
CREATE TABLE IF NOT EXISTS user_credentials (
    user                VARCHAR(20) UNIQUE NOT NULL,
    pass                VARCHAR(20) NOT NULL,
    user_id             INTEGER UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS alumni (
    -- student ID
    university_id       VARCHAR(20) NOT NULL,
    --user_id
    user_id             INTEGER NOT NULL,
    -- year of graduation
    year_of_graduation  INT(4) NOT NULL,
    -- degree type (MA, MS, PHD)
    type_of_program     VARCHAR(4) NOT NULL,
    -- what they studied
    area_of_study       VARCHAR(20),
    -- grade point average
    gpa                 VARCHAR(20) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user_credentials (user_id)
);

CREATE TABLE IF NOT EXISTS course_taken (
    university_id       VARCHAR(20) NOT NULL,
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    course_title        VARCHAR(20) NOT NULL,
    credits             INT NOT NULL,
    -- freshfall (0) / freshspri (1) / sophfall (2) / sophspri (3) / jf (4) / js (5) / sf (6) / ss (7)
    semester_taken      INT NOT NULL,
    grade               VARCHAR(2)
);
CREATE TABLE IF NOT EXISTS thesis (
    form_id                            INTEGER PRIMARY KEY AUTOINCREMENT,
    thesis                             TEXT,
    submitted_university_id            VARCHAR(20) NOT NULL,
    FOREIGN KEY (submitted_university_id) REFERENCES graduate_student (university_id),  
    FOREIGN KEY (form_id) REFERENCES forms (form_id)
);
CREATE TABLE IF NOT EXISTS forms (
    form_id                            INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_university_id            VARCHAR(20) NOT NULL,
    approved                           BIT DEFAULT 0,
    FOREIGN KEY (submitted_university_id) REFERENCES graduate_student (university_id)
);
CREATE TABLE IF NOT EXISTS graduation_application (
    form_id                            INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted_university_id            VARCHAR(20) NOT NULL,
    approved                           BIT DEFAULT 0,
    FOREIGN KEY (submitted_university_id) REFERENCES graduate_student (university_id)
);
CREATE TABLE IF NOT EXISTS forms_classes (
    form_id             INTEGER,
    university_id       VARCHAR(20) NOT NULL,
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    FOREIGN KEY (dept) REFERENCES course (dept),
    FOREIGN KEY (course_num) REFERENCES course (course_num)
);
CREATE TABLE IF NOT EXISTS program (
    program_id INT NOT NULL,
    program_field VARCHAR(20) NOT NULL,
    program_degree VARCHAR(4) NOT NULL,
    program_gpa_min FLOAT NOT NULL,
    credit_hrs INT NOT NULL,
    -- neccessary credits in program
    credit_hrs_prgm INT NOT NULL,
    -- most courses outside of program that will count towards degree
    courses_non_prgm INT NOT NULL,
    below_b INT NOT NULL,
    thesis BIT NOT NULL
);
CREATE TABLE IF NOT EXISTS MS_requirements(
    min_gpa                         VARCHAR(20),
    min_credit_hours                INTEGER,
    most_courses_outside_CS         INTEGER,
    most_grades_below_B               INTEGER
);
CREATE TABLE IF NOT EXISTS MS_required_courses(
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    course_title        VARCHAR(20) NOT NULL,
    credits             INT NOT NULL
);
CREATE TABLE IF NOT EXISTS PhD_requirements(
    min_gpa                         VARCHAR(20),
    min_credit_hours                INTEGER,
    min_credits_in_cs               INTEGER,
    most_grades_below_B             INTEGER,
    pass_thesis_Defense             BIT NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS PhD_required_courses(
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    course_title        VARCHAR(20) NOT NULL,
    credits             INT NOT NULL
);
--END OF TABLES FROM ADS THAT ARE UNCHANGED--
--ALL TABLES HERE ARE FROM APPS AND UNCHANGED--
CREATE TABLE application (
    applicationid INTEGER PRIMARY KEY AUTOINCREMENT,
    userid INT, 
    status TEXT CHECK(status IN ('application incomplete', 'application complete and under review','decision', NULL)) DEFAULT NULL,
    decision TEXT CHECK(decision IN ('admit', 'admit with aid', 'reject', 'undecided', NULL)) DEFAULT NULL,
    timestamp date NOT NULL, 

    -- Personal Info 

    name VARCHAR(255),
    address VARCHAR(255),
    ssn VARCHAR(255),
    phonenumber VARCHAR(255),

    -- Academic Info 

    degreessought TEXT CHECK(degreessought IN ('MS','PHD', NULL)) DEFAULT NULL,
    priordegrees TEXT CHECK(priordegrees IN ('BS','MS', NULL)) DEFAULT NULL,
    greverbal int(3),
    grequantitative int(3),
    priorwork VARCHAR(255),

    FOREIGN KEY (userid) REFERENCES user(userid)
);

DROP TABLE IF EXISTS transcript;
CREATE TABLE transcript (
    transcriptid INTEGER PRIMARY KEY AUTOINCREMENT,
    userid INT,
    transcriptstatus TEXT CHECK(transcriptstatus IN ('received', 'not received')) DEFAULT 'not received',

    FOREIGN KEY (userid) REFERENCES user(userid)
);

CREATE TABLE recommendationletter (
    letterid INTEGER PRIMARY KEY AUTOINCREMENT,
    userid INT,
    recname VARCHAR(100) NOT NULL,
    recemail VARCHAR(100) NOT NULL,

    FOREIGN KEY (userid) REFERENCES user(userid)
);

CREATE TABLE reviewform (

    reviewid INTEGER PRIMARY KEY AUTOINCREMENT,
    reviewerid VARCHAR(255),
    userid INT,
    finaldecision TEXT CHECK (finaldecision IN ('reject', 'borderline admit', 'admit without aid', 'admit with aid','undecided')) DEFAULT 'undecided',
    comments VARCHAR(255),
    recommendedadvisor VARCHAR(100),

    -- AppName <Last Name, First Name> 
    -- StuNum  <8 digits>

    FOREIGN KEY (userid) REFERENCES user(userid),
    FOREIGN KEY (reviewerid) REFERENCES user(userid),
    FOREIGN KEY (reviewid) REFERENCES application(applicationid)
); 
--END OF TABLES FROM APPS THAT ARE UNCHANGED--

--ALL TABLES HERE ARE FROM REGS AND UNCHANGED--
CREATE TABLE schedule (
  course_dept   VARCHAR(50) not null,
  course_num    int(4) not null,
  schedule_day  VARCHAR(10) CHECK( schedule_day IN ('M', 'T', 'W', 'R', 'F') ) not null,
  start_time    time CHECK( start_time IN ('15:00', '16:00', '18:00') ) not null,
  end_time      time CHECK( end_time IN ('17:30', '18:30', '20:30') ) not null,
  instructor_id INTEGER,
  room          VARCHAR(50),
  room_capacity int(4),
  semester      VARCHAR(10) CHECK( semester IN ('Fall', 'Spring', 'Summer' ) ) not null,
  year          int(4) not null,
  crn           VARCHAR(20) GENERATED ALWAYS AS (
    CONCAT(
        CAST(UNICODE(SUBSTRING(course_dept, 1, 1)) - UNICODE('A') + 1 AS CHAR),
        CAST(UNICODE(SUBSTRING(course_dept, 2, 1)) - UNICODE('A') + 1 AS CHAR),
        CAST(UNICODE(SUBSTRING(course_dept, 3, 1)) - UNICODE('A') + 1 AS CHAR),
        CAST(UNICODE(SUBSTRING(course_dept, 4, 1)) - UNICODE('A') + 1 AS CHAR),
        course_num,
        CASE semester
            WHEN 'Fall' THEN '1'
            WHEN 'Spring' THEN '2'
            WHEN 'Summer' THEN '3'
        END,
        year - 2021
    )
  ) STORED,

  primary key (course_dept, course_num, semester, year),
  foreign key (course_dept, course_num) references course(department, course_num),
  foreign key (instructor_id) references user(uid)
);
CREATE TABLE enrollment (
  student_uid  INTEGER not null,
  crn          varchar(20) not null,
  grade        varchar(2) DEFAULT 'IP' CHECK(grade IN ('A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'F', 'IP')),

  primary key (student_uid, crn),
  foreign key (student_uid) references student(uid),
  foreign key (crn) references schedule(crn)
);
--END OF TABLES FROM REGS THAT ARE UNCHANGED--

--THE FOLLOWING TABLES HAVE BEEN MODIFIED FROM ADS, REGS, APPS--
--from_what_database: original_table_name

--ADS: user_credential--
--REGS: user--
--APPS: user--
CREATE TABLE IF NOT EXISTS user(
    user_id             INTEGER AUTOINCREMENT,
    first_name          VARCHAR(20),
    last_name           VARCHAR(20),
    dob                 date,
    email               VARCHAR(20),
    address             VARCHAR(20),
    role                VARCHAR(20) CHECK(role IN ('admin', 'grad_sec', 'fac_adv', 'reviewer', 'instructor', 'grad_stu', 'alumni', 'applicant', 'user')) DEFAULT 'user'
);

--ADS: graduate_student--
--REGS: student--
CREATE TABLE IF NOT EXISTS student(
    uid                 VARCHAR(20) UNIQUE,
    user_id             INTEGER UNIQUE,
    advisor_id          INTEGER,
    program             VARCHAR(20) CHECK(program IN ('MS', 'PhD')),
    major               VARCHAR(20),
    gpa                 VARCHAR(20),
    cleared             BIT DEFAULT 0
);

--ADS: course--
--REGS: course--
CREATE TABLE IF NOT EXISTS course (
    department          VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    title        VARCHAR(20) NOT NULL,
    credit             INT NOT NULL
);
--ADS: course--
--REGS: course--
CREATE TABLE IF NOT EXISTS prerequisite (
    course_dep          VARCHAR(4),
    course_num          INT,
    prereq_dep          VARCHAR(4),
    prereq_num          INT NOT NULL,
    primary key (course_dep, course_num, prereq_dep, prereq_num),
    foreign key (course_dep, course_num) references course(department, course_num),
    foreign key (prereq_dep, prereq_num) references course(department, course_num)
);
--END OF TABLES FROM DATABASE THAT HAVE BEEN MODIFIED