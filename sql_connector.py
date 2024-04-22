import mysql.connector

db = mysql.connector.connect(
    host="amz-integration-phase2.crso3uorc9sy.us-east-1.rds.amazonaws.com",
    user="admin",
    password="amzamzamz",
    database="university"
)
cursor = db.cursor()


cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

table_names = ['alumni', 'course_taken', 'thesis', 'forms', 'graduation_application'
               'forms_classes', 'program', 'MS_requirements', 'MS_required_courses',
               'PhD_requirements', 'PhD_required_courses', 'application', 'transcript', 
               'recommendationletter', 'reviewform', 'priordegrees', 'schedule', 'enrollment', 
               'user', 'student', 'course', 'prerequisite']

for name in table_names:
    query = """DROP TABLE IF EXISTS """ + name + ";"
    cursor.execute(query)

query = """DROP TABLE IF EXISTS forms_classes;"""
cursor.execute(query)
query = """DROP TABLE IF EXISTS graduation_application;"""
cursor.execute(query)

#ALL TABLES HERE ARE FROM ADS AND UNCHANGED#
query = """
    CREATE TABLE IF NOT EXISTS alumni (
    university_id       VARCHAR(20) NOT NULL,
    user_id             INTEGER NOT NULL,
    year_of_graduation  INT(4) NOT NULL,
    program     VARCHAR(4) NOT NULL,
    major       VARCHAR(20),
    gpa                 VARCHAR(20) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user (user_id)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS course_taken (
    university_id       VARCHAR(20) NOT NULL,
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    course_title        VARCHAR(20) NOT NULL,
    credits             INT NOT NULL,
    semester_taken      INT NOT NULL,
    grade               VARCHAR(2)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS thesis (
    form_id                            INTEGER PRIMARY KEY AUTO_INCREMENT,
    thesis                             TEXT,
    submitted_university_id            VARCHAR(20) NOT NULL,
    FOREIGN KEY (submitted_university_id) REFERENCES student (uid),  
    FOREIGN KEY (form_id) REFERENCES forms (form_id)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS forms (
    form_id                            INTEGER PRIMARY KEY AUTO_INCREMENT,
    submitted_university_id            VARCHAR(20) NOT NULL,
    approved                           BIT DEFAULT 0,
    FOREIGN KEY (submitted_university_id) REFERENCES student (uid)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS graduation_application (
    form_id                            INTEGER PRIMARY KEY AUTO_INCREMENT,
    submitted_university_id            VARCHAR(20) NOT NULL,
    approved                           BIT DEFAULT 0,
    FOREIGN KEY (submitted_university_id) REFERENCES student (uid)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS forms_classes (
    form_id             INTEGER,
    university_id       VARCHAR(20) NOT NULL,
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    FOREIGN KEY (dept, course_num) REFERENCES course (department, course_num)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS program (
    program_id INT NOT NULL,
    program_field VARCHAR(20) NOT NULL,
    program_degree VARCHAR(4) NOT NULL,
    program_gpa_min FLOAT NOT NULL,
    credit_hrs INT NOT NULL,
    credit_hrs_prgm INT NOT NULL,
    courses_non_prgm INT NOT NULL,
    below_b INT NOT NULL,
    thesis BIT NOT NULL
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS MS_requirements(
    min_gpa                         VARCHAR(20),
    min_credit_hours                INTEGER,
    most_courses_outside_CS         INTEGER,
    most_grades_below_B               INTEGER
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS MS_required_courses(
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    course_title        VARCHAR(20) NOT NULL,
    credits             INT NOT NULL
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS PhD_requirements(
    min_gpa                         VARCHAR(20),
    min_credit_hours                INTEGER,
    min_credits_in_cs               INTEGER,
    most_grades_below_B             INTEGER,
    pass_thesis_Defense             BIT NOT NULL DEFAULT 0
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS PhD_required_courses(
    dept                VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    course_title        VARCHAR(20) NOT NULL,
    credits             INT NOT NULL
);
"""
cursor.execute(query)

#END OF TABLES FROM ADS THAT ARE UNCHANGED#

#ALL TABLES HERE ARE FROM APPS AND UNCHANGED#
query = """
CREATE TABLE IF NOT EXISTS application (
    applicationid INTEGER PRIMARY KEY AUTO_INCREMENT,
    user_id INT, 
    status TEXT CHECK(status IN ('application incomplete', 'application complete and under review','decision', NULL)) DEFAULT NULL,
    decision TEXT CHECK(decision IN ('admit', 'admit with aid', 'reject', 'undecided', NULL)) DEFAULT NULL,
    timestamp date NOT NULL,
    name VARCHAR(255),
    address VARCHAR(255),
    ssn VARCHAR(255),
    phonenumber VARCHAR(255),
    degreessought TEXT CHECK(degreessought IN ('MS','PHD', NULL)) DEFAULT NULL,
    priordegrees TEXT CHECK(priordegrees IN ('BS','MS', NULL)) DEFAULT NULL,
    greverbal int(3),
    grequantitative int(3),
    priorwork VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES user(user_id)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS transcript (
    transcriptid INTEGER PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    transcriptstatus VARCHAR(255) CHECK(transcriptstatus IN ('received', 'not received')) DEFAULT 'not received',
    FOREIGN KEY (user_id) REFERENCES user(user_id)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS recommendationletter (
    letterid INTEGER PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    recname VARCHAR(100) NOT NULL,
    recemail VARCHAR(100) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user(user_id)
);
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS reviewform (
    reviewid INTEGER PRIMARY KEY AUTO_INCREMENT,
    reviewerid INTEGER,
    user_id INT,
    finaldecision VARCHAR(255) CHECK (finaldecision IN ('reject', 'borderline admit', 'admit without aid', 'admit with aid','undecided')) DEFAULT 'undecided',
    comments VARCHAR(255),
    recommendedadvisor VARCHAR(100),
    FOREIGN KEY (user_id) REFERENCES user(user_id),
    FOREIGN KEY (reviewerid) REFERENCES user(user_id),
    FOREIGN KEY (reviewid) REFERENCES application(applicationid)
); 
"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS priordegrees (
    `applicationid` int DEFAULT NULL, `user_id` int NOT NULL, `degree_type` enum('BS', 'MS') NOT NULL, `year` varchar(4) DEFAULT NULL, `gpa` varchar(4) DEFAULT NULL, `school` varchar(255) DEFAULT NULL, `major` varchar(100) DEFAULT NULL COMMENT 'New column', PRIMARY KEY (`user_id`, `degree_type`), KEY `applicationid` (`applicationid`), CONSTRAINT `priordegrees_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`user_id`), CONSTRAINT `priordegrees_ibfk_2` FOREIGN KEY (`applicationid`) REFERENCES `application` (`applicationid`)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci
"""
cursor.execute(query)


#END OF TABLES FROM APPS THAT ARE UNCHANGED#

#ALL TABLES HERE ARE FROM REGS AND UNCHANGED#


query = """
CREATE TABLE IF NOT EXISTS schedule (
  course_dept   varchar(50) not null,
  course_num    int(4) not null,
  schedule_day  varchar(10) CHECK( schedule_day IN ('M', 'T', 'W', 'R', 'F') ) not null,
  start_time    time CHECK( start_time IN ('15:00', '16:00', '18:00') ) not null,
  end_time      time CHECK( end_time IN ('17:30', '18:30', '20:30') ) not null,
  instructor_id INTEGER,
  room          varchar(50),
  room_capacity int(4),
  semester      varchar(10) CHECK( semester IN ('Fall', 'Spring', 'Summer' ) ) not null,
  year          int(4) not null,
  crn           varchar(20) GENERATED ALWAYS AS (
    CONCAT(
        CAST(ASCII(SUBSTRING(course_dept, 1, 1)) - ASCII('A') + 1 AS CHAR),
        CAST(ASCII(SUBSTRING(course_dept, 2, 1)) - ASCII('A') + 1 AS CHAR),
        CAST(ASCII(SUBSTRING(course_dept, 3, 1)) - ASCII('A') + 1 AS CHAR),
        CAST(ASCII(SUBSTRING(course_dept, 4, 1)) - ASCII('A') + 1 AS CHAR),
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
  foreign key (instructor_id) references user(user_id)
);
"""
cursor.execute(query)

query = """CREATE INDEX idx_crn ON schedule(crn)"""
cursor.execute(query)

query = """
CREATE TABLE IF NOT EXISTS enrollment (
  student_uid  VARCHAR(20) not null,
  crn          varchar(20) not null,
  grade        varchar(2) DEFAULT 'IP' CHECK(grade IN ('A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'F', 'IP')),
  primary key (student_uid, crn),
  foreign key (student_uid) references student(uid),
  foreign key (crn) references schedule(crn)
);
"""
cursor.execute(query)

#END OF TABLES FROM REGS THAT ARE UNCHANGED#

#THE FOLLOWING TABLES HAVE BEEN MODIFIED FROM ADS, REGS, APPS#
#from_what_database: original_table_name#


#ADS: user#
#REGS: user#
#APPS: user#
query = """
CREATE TABLE IF NOT EXISTS user(
    user_id             INTEGER PRIMARY KEY AUTO_INCREMENT,
    email               varchar(50)  NOT NULL UNIQUE,
    username            varchar(50) NOT NULL,
    password            varchar(50) NOT NULL,
    first_name          VARCHAR(20),
    last_name           VARCHAR(20),
    dob                 date,
    address             VARCHAR(20),
    role                VARCHAR(20) CHECK(role IN ('admin', 'grad_sec', 'fac_adv', 'reviewer', 'instructor', 'grad_stu', 'alumni', 'applicant', 'user')) DEFAULT 'user'
);
"""
cursor.execute(query)

#ADS: student#
#REGS: student#
query = """
CREATE TABLE IF NOT EXISTS student(
    uid                 VARCHAR(20) UNIQUE,
    user_id             INTEGER UNIQUE,
    advisor_id          INTEGER,
    program             VARCHAR(20) CHECK(program IN ('MS', 'PhD')),
    major               VARCHAR(20),
    gpa                 VARCHAR(20),
    cleared             BIT DEFAULT 0
);
"""
cursor.execute(query)

#ADS: course#
#REGS: course#
query = """
CREATE TABLE IF NOT EXISTS course (
    department          VARCHAR(4) NOT NULL,
    course_num          INT NOT NULL,
    title               VARCHAR(20) NOT NULL,
    credit              INT NOT NULL,
    primary key (department, course_num)
);
"""
cursor.execute(query)

#ADS: prerequisite#
#REGS: prerequisite#
query = """
CREATE TABLE IF NOT EXISTS prerequisite (
    course_dep          VARCHAR(4),
    course_num          INT,
    prereq_dep          VARCHAR(4),
    prereq_num          INT NOT NULL,
    foreign key (course_dep, course_num) references course(department, course_num),
    foreign key (prereq_dep, prereq_num) references course(department, course_num)
);
"""
cursor.execute(query)

#END OF TABLES FROM DATABASE THAT HAVE BEEN MODIFIED#

db.commit()
cursor.close()
db.close()