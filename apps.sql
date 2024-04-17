
CREATE TABLE user (
    userid INTEGER PRIMARY KEY AUTOINCREMENT,
    email varchar(50)  NOT NULL UNIQUE,
    username varchar(50) NOT NULL,
    password varchar(50) NOT NULL,
    role TEXT CHECK(role IN ('applicant', 'admin', 'reviewer','user')) DEFAULT 'user' 
);

CREATE TABLE application (
    applicationid INTEGER PRIMARY KEY AUTOINCREMENT,
    userid INT, 
    status TEXT CHECK(status IN ('application incomplete', 'application complete and under review','decision', NULL)) DEFAULT NULL,
    decision TEXT CHECK(decision IN ('admit', 'admit with aid', 'reject', 'undecided', NULL)) DEFAULT NULL,
    timestamp date NOT NULL, 

    -- Personal Info 

    name varchar(255),
    address varchar(255),
    ssn varchar(255),
    phonenumber varchar(255),

    -- Academic Info 

    degreessought TEXT CHECK(degreessought IN ('MS','PHD', NULL)) DEFAULT NULL,
    priordegrees TEXT CHECK(priordegrees IN ('BS','MS', NULL)) DEFAULT NULL,
    greverbal int(3),
    grequantitative int(3),
    priorwork varchar(255),

    FOREIGN KEY (userid) REFERENCES user(userid)
);

DROP TABLE IF EXISTS priordegrees;
CREATE TABLE priordegrees (
    applicationid INT,
    userid INT,
    degree_type TEXT CHECK(degree_type IN ('BS', 'MS', NULL)) DEFAULT NULL,
    year varchar(4),
    gpa varchar(4),
    school varchar(255),

    FOREIGN KEY (userid) REFERENCES user(userid),
    FOREIGN KEY (applicationid) REFERENCES application(applicationid),
    PRIMARY KEY (userid, degree_type)

    -- should we do user id as foreign key or application id
    -- app id, since it would be easier to join i think
);

DROP TABLE IF EXISTS transcript;



DROP TABLE IF EXISTS transcript;
CREATE TABLE transcript (
    transcriptid INTEGER PRIMARY KEY AUTOINCREMENT,
    userid INT,
    transcriptstatus TEXT CHECK(transcriptstatus IN ('received', 'not received')) DEFAULT 'not received',

    FOREIGN KEY (userid) REFERENCES user(userid)
);

DROP TABLE IF EXISTS recommendationletter;
CREATE TABLE recommendationletter (
    letterid INTEGER PRIMARY KEY AUTOINCREMENT,
    userid INT,
    recname varchar(100) NOT NULL,
    recemail varchar(100) NOT NULL,

    FOREIGN KEY (userid) REFERENCES user(userid)
);

DROP TABLE IF EXISTS reviewform;
CREATE TABLE reviewform (

    reviewid INTEGER PRIMARY KEY AUTOINCREMENT,
    reviewerid varchar(255),
    userid INT,
    finaldecision TEXT CHECK (finaldecision IN ('reject', 'borderline admit', 'admit without aid', 'admit with aid','undecided')) DEFAULT 'undecided',
    comments varchar(255),
    recommendedadvisor varchar(100),

    -- AppName <Last Name, First Name> 
    -- StuNum  <8 digits>

    FOREIGN KEY (userid) REFERENCES user(userid),
    FOREIGN KEY (reviewerid) REFERENCES user(userid),
    FOREIGN KEY (reviewid) REFERENCES application(applicationid)
); 


-- User
INSERT INTO user (email, username, password, role) VALUES ('testemail', 'testusername', 'testpass', 'user');
INSERT INTO user (email, username, password, role) VALUES ('applicant@gmail.com', 'applicant', 'pass', 'applicant');
INSERT INTO user (email, username, password, role) VALUES ('reviewer@gmail.com', 'reviewer', 'pass', 'reviewer');
INSERT INTO user (email, username, password, role) VALUES ('admin@gmail.com', 'admin', 'pass', 'admin');

-- Application

-- INSERT INTO application (applicationid, userid, status, decision,name,address, ssn,phonenumber, degreessought,priordegrees,greverbal,grequantitative,priorwork) VALUES  
-- (100, 1, NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL);
  
-- INSERT INTO application ( userid, status, decision,name,address, ssn,phonenumber, degreessought,priordegrees,greverbal,grequantitative,priorwork) VALUES  
-- (2,'application complete and under review','undecided','AppName','123 Applicant Rd ','123-45-6789','123-456-7890','PHD','MS','170','170','former college professor');

-- Prior Degrees

INSERT INTO priordegrees VALUES (100,1,NULL,NULL,NULL,NULL);
INSERT INTO priordegrees VALUES (100,1,NULL,NULL,NULL,NULL);

INSERT INTO priordegrees VALUES (101,2,'BS','2016','4.0','University of Cambridge');
INSERT INTO priordegrees VALUES (101,2,'MS','2020','4.0','University of Cambridge');

-- Transcript

INSERT INTO transcript (transcriptid, userid, transcriptstatus) VALUES (100, 1,'not received');

-- Recommendation Letter

INSERT INTO recommendationletter (letterid, userid, recname, recemail) VALUES (100, 1,'testrecname','testrecemail');

-- Review Form

INSERT INTO reviewform (reviewid, reviewerid, userid, finaldecision,comments,recommendedadvisor) VALUES (100, 'testreviewid',1,'undecided','testcomment','testrecommendedadvisor');
