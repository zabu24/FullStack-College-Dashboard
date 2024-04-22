-- SQLBook: Code


SELECT * 
FROM user;

SELECT * 
FROM application;

select *
from priordegrees;

-- SELECT *
-- FROM transcript;

-- SELECT * 
-- FROM recommendationletter;

SELECT * 
FROM reviewform;

-- SELECT COUNT(applicationid) FROM application where userid = 8;

-- select * 
-- from priordegrees, application 
-- where priordegrees.userid = 6 and application.userid = 6;

-- select *
-- from priordegrees
-- where userid = 1 and degree_type = 'BS';

-- select *
-- from priordegrees
-- where userid = 1 and degree_type = 'MS';

-- UPDATE application 
-- SET name = '{name}', address = '{address}', ssn = '{ssn}', phonenumber = '{phonenumber}', degreessought = '{degreessought}', greverbal = '{greverbal}',  grequantitative = '{grequantitative}', priorwork = '{priorwork}' 
-- WHERE userid = {userid};


-- update application
-- set name = 'testname', address = 'testaddress', ssn = 'testssn', phonenumber = 'testpn', degreessought = 'MS', degreessought = 'MS', priordegrees = 'BS', greverbal = '100', grequantitative = '100', priorwork = 'Locksmith'
-- where userid = 1;

-- UPDATE application 
-- SET name = {name}, address = {address}, ssn = {ssn}, phonenumber = {phonenumber}, degreessought = {degreessought}, priordegrees = {priordegrees}, greverbal = {greverbal},  grequantitative = {grequantitative}, priorwork = {priorwork}
-- where userid = {userid};

-- SELECT * FROM priordegrees;

-- SELECT *
-- FROM priordegrees, application
-- WHERE priordegrees.userid = 1 AND application.userid = 1;

-- SELECT * 
-- FROM application 
-- WHERE status = 'application complete and under review'
-- ORDER BY timestamp ASC;



DELETE FROM users;
DELETE FROM application;
DELETE FROM priordegrees;
DELETE FROM transcript;
DELETE FROM reviewform;
DELETE FROM recommendationletter;