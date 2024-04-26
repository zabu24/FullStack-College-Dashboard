DROP TABLE IF EXISTS course;
CREATE TABLE course (
  department    varchar(5) not null,
  course_num    int(4) not null,
  title         varchar(50) not null,
  credit        int(4) not null,

  primary key (department, course_num)
);

DROP TABLE IF EXISTS prereq;
CREATE TABLE prereq (
  course_dep   varchar(5) not null,
  course_num   int(4) not null,
  prereq_dep   varchar(5) not null,
  prereq_num   int(4) not null,

  primary key (course_dep, course_num, prereq_dep, prereq_num),
  foreign key (course_dep, course_num) references course(department, course_num),
  foreign key (prereq_dep, prereq_num) references course(department, course_num)
);

DROP TABLE IF EXISTS schedule;
CREATE TABLE schedule (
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

DROP TABLE IF EXISTS user;
CREATE TABLE user (
  uid      INTEGER primary key not null,
  fname    varchar(50) not null,
  lname    varchar(50) not null,
  dob      date,
  address  varchar(50),
  email    varchar(50) not null unique,
  password varchar(50) not null,
  role     varchar(50) CHECK( role IN ('Admin', 'Instructor', 'GradSecretary', 'Student') ) not null
);

DROP TABLE IF EXISTS student;
CREATE TABLE student (
  uid       INTEGER primary key not null,
  program   varchar(50) CHECK( program IN ('Master''s', 'PhD') ) not null,
  major     varchar(50) DEFAULT 'Undeclared' not null,

  foreign key (uid) references user(uid)
);

DROP TABLE IF EXISTS enrollment;
CREATE TABLE enrollment (
  student_uid  INTEGER not null,
  crn          varchar(20) not null,
  grade        varchar(2) DEFAULT 'IP' CHECK(grade IN ('A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'F', 'IP')),

  primary key (student_uid, crn),
  foreign key (student_uid) references student(uid),
  foreign key (crn) references schedule(crn)
);

INSERT INTO course VALUES 
('CSCI', 6221, 'SW Paradigms', 3),
('CSCI', 6461, 'Computer Architecture', 3),
('CSCI', 6212, 'Algorithms', 3),
('CSCI', 6220, 'Machine Learning', 3),
('CSCI', 6232, 'Networks 1', 3),
('CSCI', 6233, 'Networks 2', 3),
('CSCI', 6241, 'Database 1', 3),
('CSCI', 6242, 'Database 2', 3),
('CSCI', 6246, 'Compilers', 3),
('CSCI', 6260, 'Multimedia', 3),
('CSCI', 6251, 'Cloud Computing', 3),
('CSCI', 6254, 'SW Engineering', 3),
('CSCI', 6262, 'Graphics 1', 3),
('CSCI', 6283, 'Security 1', 3),
('CSCI', 6284, 'Cryptography', 3),
('CSCI', 6286, 'Network Security', 3),
('CSCI', 6325, 'Algorithms 2', 3),
('CSCI', 6339, 'Embedded Systems', 3),
('CSCI', 6384, 'Cryptography 2', 3),
('ECE', 6241, 'Communication Theory', 3),
('ECE', 6242, 'Information Theory', 2),
('MATH', 6210, 'Logic', 2),
('CSCI', 4454, 'Augmented and Virtual Reality', 3);

INSERT INTO prereq VALUES
('CSCI', 6233, 'CSCI', 6232),
('CSCI', 6242, 'CSCI', 6241),
('CSCI', 6246, 'CSCI', 6461),
('CSCI', 6246, 'CSCI', 6212),
('CSCI', 6251, 'CSCI', 6461),
('CSCI', 6254, 'CSCI', 6221),
('CSCI', 6283, 'CSCI', 6212),
('CSCI', 6284, 'CSCI', 6212),
('CSCI', 6286, 'CSCI', 6283),
('CSCI', 6286, 'CSCI', 6232),
('CSCI', 6325, 'CSCI', 6212),
('CSCI', 6339, 'CSCI', 6461),
('CSCI', 6339, 'CSCI', 6212),
('CSCI', 6384, 'CSCI', 6284);

INSERT INTO schedule VALUES
('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Spring', 2022),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Spring', 2022),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Spring', 2022),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Spring', 2022),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Spring', 2022),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Spring', 2022),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Spring', 2022),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Spring', 2022),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Spring', 2022),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Spring', 2022),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Spring', 2022),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Summer', 2022),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Summer', 2022),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Summer', 2022),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Summer', 2022),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Summer', 2022),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Summer', 2022),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Summer', 2022),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Summer', 2022),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Summer', 2022),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Summer', 2022),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Summer', 2022),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Fall', 2022),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Fall', 2022),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Fall', 2022),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Fall', 2022),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Fall', 2022),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Fall', 2022),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Fall', 2022),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Fall', 2022),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Fall', 2022),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Fall', 2022),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Fall', 2022),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Spring', 2023),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Spring', 2023),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Spring', 2023),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Spring', 2023),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Spring', 2023),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Spring', 2023),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Spring', 2023),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Spring', 2023),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Spring', 2023),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Spring', 2023),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Spring', 2023),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Summer', 2023),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Summer', 2023),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Summer', 2023),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Summer', 2023),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Summer', 2023),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Summer', 2023),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Summer', 2023),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Summer', 2023),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Summer', 2023),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Summer', 2023),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Summer', 2023),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Fall', 2023),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Fall', 2023),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Fall', 2023),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Fall', 2023),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Fall', 2023),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Fall', 2023),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Fall', 2023),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Fall', 2023),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Fall', 2023),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Fall', 2023),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Fall', 2023),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Spring', 2024),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Spring', 2024),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Spring', 2024),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Spring', 2024),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Spring', 2024),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Spring', 2024),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Spring', 2024),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Spring', 2024),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Spring', 2024),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Spring', 2024),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Spring', 2024),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Summer', 2024),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Summer', 2024),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Summer', 2024),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Summer', 2024),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Summer', 2024),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Summer', 2024),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Summer', 2024),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Summer', 2024),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Summer', 2024),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Summer', 2024),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Summer', 2024),

('CSCI', 6221, 'M', '15:00', '17:30', null, null, null, 'Fall', 2024),
('CSCI', 6461, 'T', '15:00', '17:30', 5, null, null, 'Fall', 2024),
('CSCI', 6212, 'W', '15:00', '17:30', 6, null, null, 'Fall', 2024),
('CSCI', 6232, 'M', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6233, 'T', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6241, 'W', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6242, 'R', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6246, 'T', '15:00', '17:30', null, null, null, 'Fall', 2024),
('CSCI', 6251, 'M', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6254, 'M', '15:00', '17:30', null, null, null, 'Fall', 2024),
('CSCI', 6260, 'R', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6262, 'W', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6283, 'T', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6284, 'M', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6286, 'W', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6384, 'W', '15:00', '17:30', null, null, null, 'Fall', 2024),
('ECE', 6241, 'M', '18:00', '20:30', null, null, null, 'Fall', 2024),
('ECE', 6242, 'T', '18:00', '20:30', null, null, null, 'Fall', 2024),
('MATH', 6210, 'W', '18:00', '20:30', null, null, null, 'Fall', 2024),
('CSCI', 6339, 'R', '16:00', '18:30', null, null, null, 'Fall', 2024),
('CSCI', 4454, 'W', '15:00', '17:30', null, null, null, 'Fall', 2024);

INSERT INTO user VALUES 
(null, 'Cole', 'Driskell', '2003-04-18', null, 'scoledriskell@gwu.edu', 'student', 'Student'),
(null, 'Billie', 'Holiday', '2000-01-01', null, 'bholiday@gwu.edu', 'student', 'Student'),
(null, 'Diana', 'Krall', '2000-01-01', null, 'dkrall@gwu.edu', 'student', 'Student'),
(null, 'Test', 'Secretary', '2000-01-01', 'Test Address', 'secretary@gwu.edu', 'secretary', 'GradSecretary'),
(null, 'Bhagirath', 'Narahari', '1999-01-01', 'SEH 5800', 'narahari@gwu.edu', 'instructor', 'Instructor'),
(null, 'Hyeong-Ah', 'Choi', '1999-01-01', 'SEH 5850', 'hchoi@gwu.edu', 'instructor', 'Instructor'),
(null, 'Test', 'Admin', '1999-01-01', 'Test Address', 'admin@gwu.edu', 'admin', 'Admin');

INSERT INTO student VALUES 
(1, 'PhD', 'Computer Science');

INSERT INTO student (uid, program) VALUES
(2, 'Master''s'),
(3, 'Master''s');

INSERT INTO enrollment (student_uid, crn) VALUES
(2, 31939646123),
(2, 31939621223);
