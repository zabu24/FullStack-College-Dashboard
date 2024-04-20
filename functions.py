"""
these will be all the functions that we need for main.py
"""

import sqlite3
import random
import mysql.connector
import mysql.connector.cursor


def connect_db():
    """connect to the mysql database"""
    db = mysql.connector.connect(
        host="amz-integration-phase2.crso3uorc9sy.us-east-1.rds.amazonaws.com",
        user="admin",
        passwd="amzamzamz",
        database="university",
        autocommit=True,
    )
    ##pointer to mysql database

    return db


def check_login(
    email: str, password: str, db: mysql.connector.connection.MySQLConnection
) -> dict:
    """checks the login, then returns all data related to the user
    (UserID, Email, Username, Password, Role)"""

    cursor = db.cursor(dictionary=True)

    checklogin = "SELECT * FROM user WHERE email = %s AND password = %s"
    checkloginvalues = (email, password)

    cursor.execute(checklogin, checkloginvalues)

    userdata = cursor.fetchone()
    if userdata is not None:
        cursor.close()
        return userdata

    return None


def grab_role(userid, db: mysql.connector.connection.MySQLConnection) -> dict:
    """grabs the role related to the user"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT role FROM user WHERE userid = '{userid}'")
    role = cursor.fetchone()

    return role


def check_email(email: str, db: mysql.connector.connection.MySQLConnection) -> dict:
    """Validates the existence of an email in the database"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT email FROM user WHERE email = '{email}'")
    email = cursor.fetchone()

    return email


def add_user(
    email: str,
    username: str,
    password: str,
    db: mysql.connector.connection.MySQLConnection,
    role="user",
) -> bool:
    """Add a user to the USER table in the database"""

    cursor = db.cursor(dictionary=True)

    adduser = (
        "INSERT INTO user (email, username, password, role) VALUES (%s, %s, %s, %s)"
    )
    adduservalues = (email, username, password, role)

    cursor.execute(adduser, adduservalues)

    return True


def get_app_data(userid: str, db: mysql.connector.connection.MySQLConnection) -> dict:
    """Retrieves all application data for the specified user"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        f"SELECT * FROM application JOIN recommendationletter ON application.userid = recommendationletter.userid WHERE application.userid = '{userid}'"
    )
    user_data = cursor.fetchone()

    # Send back the user data
    return user_data


def get_app_data_appid(
    applicationid: str, db: mysql.connector.connection.MySQLConnection
) -> dict:
    """Retrieves all application data for the specified application"""
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        f"SELECT * FROM application JOIN recommendationletter ON application.applicationid = recommendationletter.letterid WHERE application.applicationid = '{applicationid}'"
    )
    user_data = cursor.fetchone()

    # Send back the user data
    return user_data


def get_degrees_appid(applicationid: str) -> tuple:
    """Generates a tuple containing information for the BS and MS in the
    following order (BS_Info, MS_Info)"""

    priordegreeinfo = get_prior_degree_info_appid(applicationid, connect_db())
    priordegreeinfoBS = []
    priordegreeinfoMS = []

    # Check the amount of priordegrees, and pass in all the values to the
    # respective variable (priordegreeinfoBS or priordegreeinfoMS ) i.e. If
    # there are 2 rows in priordegrees, it means they have 2 a BS and a MS
    if len(priordegreeinfo) == 2:
        priordegreeinfoBS = priordegreeinfo[0]
        priordegreeinfoMS = priordegreeinfo[1]
    elif len(priordegreeinfo) == 1:
        priordegreeinfoBS = priordegreeinfo[0]
    else:
        print("No Prior Degrees found")

    # return a tuple containing info for both degrees (BS_Info, MS_Info)
    return priordegreeinfoBS, priordegreeinfoMS


def get_prior_degree_info_appid(
    applicationid: str, db: mysql.connector.connection.MySQLConnection
) -> dict:
    """Fetches the prior_degree info for a given userid from the database"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        f"SELECT * FROM priordegrees WHERE applicationid = '{applicationid}'"
    )
    info = cursor.fetchall()

    return info


def get_pending_review_apps(
    userid: str, db: mysql.connector.connection.MySQLConnection
) -> dict:
    """Retrieves all applications that are pending review"""
    cursor = db.cursor(dictionary=True)

    # cursor.execute(
    #     f"SELECT * FROM application WHERE applicationid NOT IN (SELECT reviewid FROM been_reviewed WHERE reviewerid = 2) ORDER BY timestamp ASC"
    # )

    cursor.execute(
        f"SELECT * FROM application LEFT JOIN user ON application.userid = user.userid LEFT JOIN recommendationletter on application.applicationid = recommendationletter.letterid INNER JOIN transcript ON application.applicationid = transcript.transcriptid WHERE applicationid NOT IN (SELECT reviewid FROM been_reviewed WHERE reviewerid = '{userid}') AND application.status = 'application complete and under review' AND role = 'applicant' AND transcriptstatus = 'received' AND recommendationletter.status = 'received' ORDER BY timestamp ASC"
    )
    apps = cursor.fetchall()

    return apps


def num_applications(db: mysql.connector.connection.MySQLConnection) -> str:
    """Checks for the current number of applications. Takes the cursor and
    returns (Number of Applications)"""
    cursor = db.cursor(dictionary=True)
    number = 0

    cursor.execute("SELECT COUNT(applicationid) FROM application")
    number = cursor.fetchone()

    return number[0]


def save_app(
    userid: str,
    firstname: str,
    lastname: str,
    address: str,
    ssn: str,
    phonenumber: str,
    priordegrees: dict,
    degreessought: str,
    areas_interest: str,
    greverbal: str,
    grequantitative: str,
    priorwork: str,
    greyearofexam: str,
    greadvancedscore: str,
    greadvancedsubject: str,
    semester: str,
    year: str,
    rec_name: str,
    rec_email: str,
) -> None:
    """Saves all current progress from the application form into the application
    table"""

    db = connect_db()
    cursor = db.cursor(dictionary=True)

    # if the prior degree is not specified, then continue with num_degrees = 0
    if priordegrees is not None:
        num_degrees = len(priordegrees.keys())
    else:
        num_degrees = 0

    # 2 degrees implies MS is the highest
    if num_degrees == 2:
        priordegree = "MS"
    # 1 degree implies BS is the highest
    elif num_degrees == 1:
        priordegree = "BS"
    else:
        priordegree = None

    validate = app_exists(userid, connect_db())["count"]

    # if there are no application entries for the specified user
    if validate == 0:
        """
          ___                  __   _              __    _                    ____         ___    
         / _ |   ___    ___   / /  (_) ____ ___ _ / /_  (_) ___   ___        /  _/  ___   / _/ ___
        / __ |  / _ \  / _ \ / /  / / / __// _ `// __/ / / / _ \ / _ \      _/ /   / _ \ / _/ / _ \
       /_/ |_| / .__/ / .__//_/  /_/  \__/ \_,_/ \__/ /_/  \___//_//_/     /___/  /_//_//_/   \___/
              /_/    /_/                                                                          
        """

        saveinsertapp = """
        INSERT INTO application
        (userid, status, decision, timestamp, firstname, lastname,
        address, ssn, phonenumber, degreessought, areas_interest, priordegrees,
        greverbal, grequantitative, greyearofexam, greadvancedscore, greadvancedsubject,
        priorwork, semester, year)
        VALUES
        (%s, %s, %s, CURRENT_TIMESTAMP, %s, %s,
        %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s,
        %s, %s, %s)
    """

        saveinsertappvalues = (
            userid,
            "application incomplete",
            "undecided",
            firstname,
            lastname,
            address,
            ssn,
            phonenumber,
            degreessought,
            areas_interest,
            priordegree,
            greverbal,
            grequantitative,
            greyearofexam,
            greadvancedscore,
            greadvancedsubject,
            priorwork,
            semester,
            year,
        )

        cursor.execute(saveinsertapp, saveinsertappvalues)

        """
           ___          _                    ___                                     ____         ___    
          / _ \  ____  (_) ___   ____       / _ \ ___   ___ _  ____ ___  ___        /  _/  ___   / _/ ___
         / ___/ / __/ / / / _ \ / __/      / // // -_) / _ `/ / __// -_)/ -_)      _/ /   / _ \ / _/ / _ \
        /_/    /_/   /_/  \___//_/        /____/ \__/  \_, / /_/   \__/ \__/      /___/  /_//_//_/   \___/
                                                      /___/                                              
        """

        app_id = get_app_id(connect_db(), userid)

        # loop through prior degrees and add each one to prior degrees table
        for i in range(num_degrees):
            degree_type = list(priordegrees.keys())[i]
            degree_dict = priordegrees[degree_type]
            cursor.execute(
                f"INSERT into priordegrees \
                (applicationid, userid, degree_type, year, \
                gpa, school, major) \
                VALUES ('{app_id}', '{userid}', '{degree_type}', '{degree_dict['year']}', \
                '{degree_dict['gpa']}', '{degree_dict['university']}', '{degree_dict['major']}')"
            )

        """
           ___                                              __        __    _                    __        __   __            
          / _ \ ___  ____ ___   __ _   __ _  ___   ___  ___/ / ___ _ / /_  (_) ___   ___        / /  ___  / /_ / /_ ___   ____
         / , _// -_)/ __// _ \ /  ' \ /  ' \/ -_) / _ \/ _  / / _ `// __/ / / / _ \ / _ \      / /__/ -_)/ __// __// -_) / __/
        /_/|_| \__/ \__/ \___//_/_/_//_/_/_/\__/ /_//_/\_,_/  \_,_/ \__/ /_/  \___//_//_/     /____/\__/ \__/ \__/ \__/ /_/  
                                                                                                                     
        """
        cursor.execute(
            f"INSERT into recommendationletter (userid, rec_name, rec_email, status) VALUES ('{userid}', '{rec_name}', '{rec_email}', 'not received')"
        )

    else:

        """
          ___                  __   _              __    _                    ____         ___    
         / _ |   ___    ___   / /  (_) ____ ___ _ / /_  (_) ___   ___        /  _/  ___   / _/ ___
        / __ |  / _ \  / _ \ / /  / / / __// _ `// __/ / / / _ \ / _ \      _/ /   / _ \ / _/ / _ \
       /_/ |_| / .__/ / .__//_/  /_/  \__/ \_,_/ \__/ /_/  \___//_//_/     /___/  /_//_//_/   \___/
              /_/    /_/                                                                          
        """

        saveupdateapp = """
        UPDATE application
        SET firstname = %s, lastname = %s, address = %s,
        ssn = %s, phonenumber = %s, degreessought = %s,
        areas_interest = %s, priordegrees = %s,
        greverbal = %s, grequantitative = %s,
        priorwork = %s, semester = %s, year = %s,
        greyearofexam = %s, greadvancedscore = %s,
        greadvancedsubject = %s
        WHERE userid = %s
    """

        saveupdateappvalues = (
            firstname,
            lastname,
            address,
            ssn,
            phonenumber,
            degreessought,
            areas_interest,
            priordegree,
            greverbal,
            grequantitative,
            priorwork,
            semester,
            year,
            greyearofexam,
            greadvancedscore,
            greadvancedsubject,
            userid,
        )

        cursor.execute(saveupdateapp, saveupdateappvalues)

        # Delete previous entries
        cursor.execute(f"DELETE FROM priordegrees WHERE userid = '{userid}'")
        # Prior degree info insertion
        app_id = get_app_id(connect_db(), userid)

        """
           ___          _                    ___                                     ____         ___    
          / _ \  ____  (_) ___   ____       / _ \ ___   ___ _  ____ ___  ___        /  _/  ___   / _/ ___
         / ___/ / __/ / / / _ \ / __/      / // // -_) / _ `/ / __// -_)/ -_)      _/ /   / _ \ / _/ / _ \
        /_/    /_/   /_/  \___//_/        /____/ \__/  \_, / /_/   \__/ \__/      /___/  /_//_//_/   \___/
                                                      /___/                                              
        """

        # loop through prior degrees and add each one to prior degrees table
        for i in range(num_degrees):
            degree_type = list(priordegrees.keys())[i]
            degree_dict = priordegrees[degree_type]

            savepd = """
    INSERT INTO priordegrees
    (applicationid, userid, degree_type, year, gpa, school, major)
    VALUES
    (%(app_id)s, %(userid)s, %(degree_type)s, %(year)s, %(gpa)s, %(school)s, %(major)s)
"""

            savepdvalues = {
                "app_id": app_id,
                "userid": userid,
                "degree_type": degree_type,
                "year": degree_dict["year"],
                "gpa": degree_dict["gpa"],
                "school": degree_dict["university"],
                "major": degree_dict["major"],
            }

            cursor.execute(savepd, savepdvalues)

        """
           ___                                              __        __    _                    __        __   __            
          / _ \ ___  ____ ___   __ _   __ _  ___   ___  ___/ / ___ _ / /_  (_) ___   ___        / /  ___  / /_ / /_ ___   ____
         / , _// -_)/ __// _ \ /  ' \ /  ' \/ -_) / _ \/ _  / / _ `// __/ / / / _ \ / _ \      / /__/ -_)/ __// __// -_) / __/
        /_/|_| \__/ \__/ \___//_/_/_//_/_/_/\__/ /_//_/\_,_/  \_,_/ \__/ /_/  \___//_//_/     /____/\__/ \__/ \__/ \__/ /_/  
                                                                                                                     
        """

        cursor.execute(
            f"UPDATE recommendationletter SET rec_name = '{rec_name}', rec_email = '{rec_email}' WHERE userid = '{userid}'"
        )

    change_user_role(userid, "applicant", connect_db())

    cursor.close()

    return


def submit_app(userid: str, db: mysql.connector.connection.MySQLConnection) -> None:
    """Submits current application info (Work in Progress)"""

    cursor = db.cursor(dictionary=True)

    uid = generate_uid()
    # Change application status
    cursor.execute(
        f"UPDATE application \
        SET status = 'application complete and under review',\
        timestamp = CURRENT_TIMESTAMP, uid = '{uid}' \
        WHERE userid = '{userid}'"
    )

    app_id = get_app_id(connect_db(), userid)

    transcript_check = validate_transcript(app_id, connect_db())

    print("check:", transcript_check)

    if transcript_check:
        cursor.execute(
            f"INSERT INTO transcript (userid, transcriptstatus) VALUES ('{userid}', 'not received')"
        )

    return


def submit_review(
    userid,
    reviewerid,
    rating,
    generic,
    credible,
    gas_decision,
    missing_course,
    reasons_reject,
    reviewer_comment,
    recommended_advisor,
    final_decision,
    db,
):

    cursor = db.cursor(dictionary=True)

    reviewid = get_app_id(connect_db(), userid)

    if not final_decision:
        final_decision = "undecided"
    else:
        cursor.execute(
            f"UPDATE application SET status = 'decision', decision = '{final_decision}' WHERE userid = '{userid}'"
        )

    cursor.execute(
        f"INSERT into reviewform (reviewid, userid, reviewerid, rating, generic, credible, gas_decision, missing_course, reasons_reject, reviewer_comment, recommended_advisor, review_status, finaldecision, timestamp) VALUES ('{reviewid}', '{userid}', '{reviewerid}', '{rating}', '{generic}', '{credible}', '{gas_decision}', '{missing_course}', '{reasons_reject}', '{reviewer_comment}', '{recommended_advisor}', 'reviewed', '{final_decision}', CURRENT_TIMESTAMP)"
    )

    cursor.execute(
        f"INSERT into been_reviewed (reviewerid, reviewid) VALUES ('{reviewerid}', '{reviewid}')"
    )

    return


def degree_info(num_degree: int, form):
    """Generates a dictionary of information for a specfied users prior degree
    info"""

    if num_degree == 1:
        result = {
            "BS": {
                "year": form.get("yearreceived_bs"),
                "major": form.get("major_bs"),
                "gpa": form.get("gpa_bs"),
                "university": form.get("university_bs"),
            }
        }
    else:
        result = {
            "BS": {
                "year": form.get("yearreceived_bs"),
                "gpa": form.get("gpa_bs"),
                "university": form.get("university_bs"),
                "major": form.get("major_bs"),
            },
            "MS": {
                "year": form.get("yearreceived_ms"),
                "gpa": form.get("gpa_ms"),
                "university": form.get("university_ms"),
                "major": form.get("major_ms"),
            },
        }

    return result


def app_exists(userid: str, db: mysql.connector.connection.MySQLConnection) -> dict:
    """Validates the existence of an application in the database for a specified
    userid"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        f"SELECT COUNT(applicationid) AS count FROM application WHERE userid = '{userid}'"
    )

    result = cursor.fetchone()

    return result


def get_app_status(db: mysql.connector.connection.MySQLConnection, userid: str) -> str:
    """Fetches the status of an application given a userid"""
    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT status FROM application WHERE userid = {userid}")
    status = cursor.fetchone()

    return status["status"]


def get_app_id(db: mysql.connector.connection.MySQLConnection, userid: str) -> str:
    """Fetches the applicationid for a given userid"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT applicationid FROM application WHERE userid = {userid}")
    app_id = cursor.fetchone()

    if not app_id:
        return None

    return app_id["applicationid"]


def get_prior_degree_info(
    userid: str, db: mysql.connector.connection.MySQLConnection
) -> dict:
    """Fetches the prior_degree info for a given userid from the database"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT * FROM priordegrees WHERE userid = '{userid}'")
    info = cursor.fetchall()

    return info


def clear_session(session) -> None:
    """Clears all session variables"""

    if "username" in session:
        session.pop("username")
    if "email" in session:
        session.pop("email")
    if "role" in session:
        session.pop("role")
    if "question_history" in session:
        session.pop("question_history")
    if "response_history" in session:
        session.pop("response_history")

    session.clear()

    return


def check_uid(id: int, db: mysql.connector.connection.MySQLConnection) -> bool:
    """Checks to see if a uid exists in the application table"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT * FROM application WHERE uid = '{id}'")
    check = cursor.fetchall()

    # If an application entry contains the specified uid, then return true
    if len(check) > 0:
        return True

    return False


def generate_uid() -> int:
    """Generates a unique uid"""

    # The generated uid has not be checked against the application table
    notchecked = True

    while notchecked:

        # Generate an 8 digit number
        uid = random.randint(10000000, 99999999)
        # Check to see if the generated uid exists in the database If not,
        # then break out of the while loop and return the newly generated
        # uid
        if not check_uid(uid, connect_db()):
            notchecked = False

    return uid


def get_uid(userid, db):
    """Retrieves a user's UID given a userid"""
    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT uid FROM application WHERE userid = '{userid}'")

    uid = cursor.fetchone()

    return uid


def get_degrees(userid: str) -> tuple:
    """Generates a tuple containing information for the BS and MS in the
    following order (BS_Info, MS_Info)"""

    priordegreeinfo = get_prior_degree_info(userid, connect_db())
    priordegreeinfoBS = []
    priordegreeinfoMS = []

    # Check the amount of priordegrees, and pass in all the values to the
    # respective variable (priordegreeinfoBS or priordegreeinfoMS ) i.e. If
    # there are 2 rows in priordegrees, it means they have 2 a BS and a MS
    if len(priordegreeinfo) == 2:
        priordegreeinfoBS = priordegreeinfo[0]
        priordegreeinfoMS = priordegreeinfo[1]
    elif len(priordegreeinfo) == 1:
        priordegreeinfoBS = priordegreeinfo[0]
    else:
        print("No Prior Degrees found")

    # return a tuple containing info for both degrees (BS_Info, MS_Info)
    return priordegreeinfoBS, priordegreeinfoMS


def get_user_info(userid: str, db: mysql.connector.connection.MySQLConnection) -> dict:
    """Get User Info"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT * FROM user WHERE userid = '{userid}'")
    user_info = cursor.fetchone()

    return user_info


def get_users(db) -> dict:
    """Retrieves all user's and their corresponding information within the user table"""

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()

    return users


def delete_user(
    userid: str, role: str, db: mysql.connector.connection.MySQLConnection
) -> None:
    """Deletes a user from the database"""

    cursor = db.cursor()

    if role in ["reviewer", "chair"]:
        # Delete user from the been_reviewed table
        cursor.execute(f" DELETE FROM been_reviewed WHERE reviewerid = '{userid}'")
        # Delete user from the reviewform table
        cursor.execute(f" DELETE FROM reviewform WHERE reviewerid = '{userid}'")
    else:

        # app_id = reviewid, need review id to remove from been_reviewed
        review_id = get_app_id(connect_db(), userid)

        # Delete user from the been_reviewed table
        cursor.execute(f" DELETE FROM been_reviewed WHERE reviewid = '{review_id}'")
        # Delete user from the reviewform table
        cursor.execute(f" DELETE FROM reviewform WHERE userid = '{userid}'")
        # Delete user from the recommendationletter table
        cursor.execute(f" DELETE FROM recommendationletter WHERE userid = '{userid}'")
        # Delete user from the transcript table
        cursor.execute(f" DELETE FROM transcript WHERE userid = '{userid}'")
        # Delete user from the priordegrees table
        cursor.execute(f" DELETE FROM priordegrees WHERE userid = '{userid}'")
        # Delete user from the application table
        cursor.execute(f" DELETE FROM application WHERE userid = '{userid}'")

    # Delete user from the user table
    cursor.execute(f"DELETE FROM user WHERE userid = '{userid}'")

    db.commit()


def change_user_role(
    userid: str, role: str, db: mysql.connector.connection.MySQLConnection
) -> str:
    """Changes the role of a user in the database"""

    cursor = db.cursor(dictionary=True)

    # Change user's role
    cursor.execute(f"UPDATE user SET role = '{role}' WHERE userid = '{userid}'")

    db.commit()

    cursor.close()


def get_user_role(userid: str, db: mysql.connector.connection.MySQLConnection) -> str:
    """Retrieves the specified user's role given a userid"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT role FROM user WHERE userid = '{userid}'")
    role = cursor.fetchone()

    if role:
        return role["role"]

    return None


def update_session_variables(userid: str, session) -> None:
    """Updates all session variables using current data"""

    user_data = get_user_info(userid, connect_db())

    session["userid"] = user_data["userid"]
    session["username"] = user_data["username"]
    session["email"] = user_data["email"]
    session["role"] = user_data["role"]

    return


def get_rec_info(userid: str, db: mysql.connector.connection.MySQLConnection) -> dict:
    """Retrieves all information from the recommendationletter table given a userid"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(f"SELECT * FROM recommendationletter WHERE userid = '{userid}'")
    info = cursor.fetchone()

    return info


def validate_review(
    app_id: str, db: mysql.connector.connection.MySQLConnection
) -> bool:
    """Checks to see if a review with the given application id exists in the database
    True means no reviews, False means there exists reviews"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM reviewform WHERE reviewid = '{app_id}'")
    info = cursor.fetchall()

    if len(info) == 0:
        return True
    else:
        return False


def validate_review_reviewer(reviewid, reviewerid, db) -> bool:
    """Checks to see if a review with the given application id and reviewer id exists in the database
    True means yes reviews, False means no reviews"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"SELECT reviewid, reviewerid FROM reviewform WHERE reviewid = '{reviewid}' AND reviewerid = '{reviewerid}'"
    )
    result = cursor.fetchall()

    if len(result) > 0:
        return True
    else:
        return False


def validate_transcript(
    app_id: str, db: mysql.connector.connection.MySQLConnection
) -> bool:
    """Checks to see if a transcript with the given application id exists in tshe database
    if True, then there are no transcript, if False, then transcripts exist"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM transcript WHERE transcriptid = '{app_id}'")
    info = cursor.fetchall()

    if len(info) == 0:
        return True
    else:
        return False


def get_review_info(
    app_id: str, db: mysql.connector.connection.MySQLConnection
) -> dict:
    """Retreives all data associated with an application (application, transcript, recommendation, review form) as a dict"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"SELECT * FROM application LEFT JOIN transcript ON application.applicationid = transcript.transcriptid LEFT JOIN recommendationletter ON application.applicationid = recommendationletter.letterid INNER JOIN reviewform ON application.applicationid = reviewform.reviewid WHERE application.applicationid = '{app_id}'"
    )
    info = cursor.fetchone()

    return info


def get_review_for_reviewer(app_id, reviewerid, db):
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"SELECT * FROM application LEFT JOIN transcript ON application.applicationid = transcript.transcriptid LEFT JOIN recommendationletter ON application.applicationid = recommendationletter.letterid INNER JOIN reviewform ON application.applicationid = reviewform.reviewid WHERE applicationid = '{app_id}' and reviewerid = '{reviewerid}'"
    )
    info = cursor.fetchone()

    return info


def get_reviewer_id(userid: str, db) -> str:

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT reviewerid FROM reviewform WHERE userid = '{userid}'")
    result = cursor.fetchone()

    return result["reviewerid"]


def get_review_status(
    app_id: str, db: mysql.connector.connection.MySQLConnection
) -> str:
    """Retrievews the status of a particular review given a userid"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT review_status FROM reviewform WHERE reviewid = '{app_id}'")
    status = cursor.fetchone()

    if not status or len(status) == 0:
        return "not reviewed"

    return status["review_status"]


def get_all_reviewed_info(db: mysql.connector.connection.MySQLConnection) -> dict:
    """Returns the info for all reviewed applications"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"SELECT * FROM application JOIN transcript ON application.userid = transcript.userid JOIN recommendationletter ON transcript.userid = recommendationletter.userid JOIN reviewform ON application.applicationid = reviewform.reviewid WHERE review_status = 'reviewed'"
    )
    info = cursor.fetchall()

    return info


def get_pending_review_form(db: mysql.connector.connection.MySQLConnection) -> dict:
    """This returns the review form info for undecided applications"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"SELECT * FROM reviewform INNER JOIN application ON finaldecision = decision and reviewid = applicationid LEFT JOIN transcript ON transcript.transcriptid = applicationid LEFT JOIN recommendationletter ON applicationid = letterid WHERE finaldecision = 'undecided' AND review_status = 'reviewed' AND transcriptstatus = 'received' AND recommendationletter.status = 'received'"
    )
    info = cursor.fetchall()

    return info


def set_transcript_status(
    status: str, userid: str, db: mysql.connector.connection.MySQLConnection
) -> None:
    """Sets the transcript status for the given users application"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"UPDATE transcript SET transcriptstatus = '{status}' WHERE userid = '{userid}'"
    )

    return


def get_transcript_status(
    userid: str, db: mysql.connector.connection.MySQLConnection
) -> str:
    """Retreives the transcript status for the given user's application"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT transcriptstatus FROM transcript WHERE userid = '{userid}'")
    status = cursor.fetchone()

    if not status:
        return "not received"

    return status["transcriptstatus"]


def set_final_decision(
    decision: str, app_id: str, db: mysql.connector.connection.MySQLConnection
) -> None:
    """Sets the final decision for the given user's application"""

    cursor = db.cursor(dictionary=True)

    cursor.execute(
        f"UPDATE application SET decision = '{decision}', status = 'decision' WHERE applicationid = '{app_id}'"
    )

    cursor.execute(
        f"UPDATE reviewform SET finaldecision = '{decision}' WHERE reviewid = '{app_id}'"
    )

    return


def get_transcript_info(db: mysql.connector.connection.MySQLConnection) -> list:
    """Get all transcript data that is not received, needs to be updated before reviewform can be submitted"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"SELECT application.userid, firstname, lastname, transcriptstatus FROM application JOIN transcript ON application.userid = transcript.userid WHERE transcriptstatus = 'not received'"
    )
    info = cursor.fetchall()

    return info


def delete_reviewform(
    reviewerid: str, reviewid: str, db: mysql.connector.connection.MySQLConnection
) -> None:
    """Deletes the reviewform corresponding to the given reviewerid and reviewid"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(
        f"DELETE FROM been_reviewed WHERE (reviewerid = '{reviewerid}') AND (reviewid = '{reviewid}')"
    )
    cursor.execute(
        f"DELETE FROM reviewform WHERE (reviewerid = '{reviewerid}') AND (reviewid = '{reviewid}')"
    )

    return


def get_decision(userid: str, db: mysql.connector.connection.MySQLConnection) -> str:
    """Retrieves the application decision for the given user's application"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT decision FROM application WHERE userid = '{userid}'")
    decision = cursor.fetchone()

    return decision["decision"]


def get_rec_status(userid: str, db: mysql.connector.connection.MySQLConnection) -> str:
    """Retrieves the recommendation letter status for the given user's application"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT status FROM recommendationletter WHERE userid = '{userid}'")
    status = cursor.fetchone()

    return status["status"]


def get_history(db: mysql.connector.connection.MySQLConnection) -> dict:
    """Retrieves all the decided applications"""

    cursor = db.cursor(dictionary=True)
    cursor.execute(f"SELECT * from application WHERE status = 'decision'")
    history = cursor.fetchall()

    return history


def reset_database() -> None:
    """Clears all info in all tables, and inserts default accounts/dummy data"""

    db = connect_db()
    cursor = db.cursor(dictionary=True)

    # Disable foreign key checks
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")

    cursor.execute(" DELETE FROM user; ")
    cursor.execute(" ALTER TABLE user AUTO_INCREMENT = 1 ")

    cursor.execute("DELETE FROM application;")
    cursor.execute("ALTER TABLE application AUTO_INCREMENT = 1;")

    cursor.execute(" DELETE FROM priordegrees;")

    cursor.execute(" DELETE FROM transcript;")
    cursor.execute(" ALTER TABLE transcript AUTO_INCREMENT = 1 ")

    cursor.execute(" DELETE FROM recommendationletter;")
    cursor.execute(" ALTER TABLE recommendationletter AUTO_INCREMENT = 1 ")

    cursor.execute(" DELETE FROM reviewform;")
    cursor.execute(" ALTER TABLE reviewform AUTO_INCREMENT = 1 ")

    cursor.execute(" DELETE FROM been_reviewed; ")

    # Re-enable foreign key checks
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")

    # Start State

    cursor.execute(
        " INSERT INTO user ( email, username, password, role) VALUES ('gs@gmail.com', 'gs', 'pass', 'gs'); "
    )
    cursor.execute(
        " INSERT INTO user ( email, username, password, role) VALUES ('chair@gmail.com', 'chair', 'pass', 'chair'); "
    )
    cursor.execute(
        " INSERT INTO user ( email, username, password, role) VALUES ('narahari@gmail.com', 'Bhagirath', 'pass', 'reviewer'); "
    )
    cursor.execute(
        " INSERT INTO user ( email, username, password, role) VALUES ('wood@gmail.com', 'Tim', 'pass', 'reviewer'); "
    )
    cursor.execute(
        " INSERT INTO user ( email, username, password, role) VALUES ('heller@gmail.com', 'Rachelle', 'pass', 'reviewer'); "
    )
    cursor.execute(
        " INSERT INTO user ( email, username, password, role) VALUES ('admin@gmail.com', 'sysadmin', 'pass', 'admin'); "
    )

    # John Lennon

    cursor.execute(
        "INSERT INTO user ( userid, email, username, password, role) VALUES (7, 'johnlennon@gmail.com', 'johnlennon', 'pass', 'applicant');"
    )
    cursor.execute(
        "INSERT INTO application (applicationid, userid, status, decision, timestamp, firstname, lastname, address, ssn, phonenumber, degreessought, areas_interest, priordegrees, greverbal, grequantitative, greyearofexam, greadvancedscore, greadvancedsubject, priorwork, uid, semester, year) VALUES (1, 7, 'application complete and under review', 'undecided', CURRENT_TIMESTAMP, 'John', 'Lennon', '123 Main St, City, Country', '111-11-1111', '555-123-4567', 'MS', 'Computer Science', 'BS', '160', '165', '2022', '115', 'Math','Software Engineer', 12312312, 'Fall', '2025')"
    )
    cursor.execute(
        "INSERT INTO priordegrees (applicationid, userid, degree_type, year, gpa, school, major)VALUES (1, 7, 'BS', '2018', '3.80', 'George Washington University', 'Computer Science')"
    )
    cursor.execute(
        "INSERT INTO recommendationletter (letterid, userid, rec_name, rec_email, rec_letter, status)VALUES (1, 7, 'Yoko Ono', 'yoko@example.com', 'Strongly recommend John for the program', 'received')"
    )
    cursor.execute(
        "INSERT INTO transcript (userid, transcriptstatus) VALUES (7, 'received')"
    )

    # Ringo Starr
    cursor.execute(
        "INSERT INTO user ( userid, email, username, password, role) VALUES (8, 'ringostarr@gmail.com', 'ringostarr', 'pass', 'applicant');"
    )
    cursor.execute(
        "INSERT INTO application (userid, status, decision, applicationid,firstname, lastname, address, ssn, phonenumber, degreessought, areas_interest, greverbal, grequantitative, greyearofexam, priorwork, uid, semester, year) VALUES (8, 'application incomplete', 'undecided', 2,'Ringo', 'Starr', '456 Oak St, Town, Country', '222-11-1111', '555-987-6543', 'PHD', 'Physics', '155', '160', '2023', 'Research Assistant', 66666666,'Spring', '2025');"
    )
    cursor.execute(
        "INSERT INTO priordegrees (applicationid, userid, degree_type, year, gpa, school, major) VALUES (2,8, 'BS', '2017', '3.6', 'ABC University', 'Physics');"
    )
    cursor.execute(
        "INSERT INTO recommendationletter (letterid, userid, rec_name, rec_email, status) VALUES (2, 8, 'Dr. Smith', 'smith@example.com', 'not received');"
    )
    cursor.execute(
        "INSERT INTO transcript (userid, transcriptstatus) VALUES (8, 'not received')"
    )

    return
