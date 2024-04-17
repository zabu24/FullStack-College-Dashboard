
--ALL TABLES HERE ARE FROM ADS AND UNCHANGED--
CREATE TABLE IF NOT EXISTS user_credentials (
    user                VARCHAR(20) UNIQUE NOT NULL,
    pass                VARCHAR(20) NOT NULL,
    user_id             INTEGER UNIQUE NOT NULL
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
    major               VARCHAR(20)
);

--END OF TABLES FROM DATABASE THAT HAVE BEEN MODIFIED