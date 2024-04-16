import sqlite3
from flask import Flask, session, render_template, redirect, url_for, request, flash


app = Flask('app')
app.secret_key = "HereGoesASecretKey"

# Function to authenticate user credentials
def authenticate(email, password):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE email = ? AND password = ?", (email, password))
    user = cursor.fetchone()
    conn.close()
    return user

from flask import flash

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = authenticate(email, password)

        if user:
            session['uid'] = user[0]
            session['f_name'] = user[1]
            session['l_name'] = user[2]
            session['dob'] = user[3]
            session['address'] = user[4]
            session['email'] = user[5]
            session['password'] = user[6]
            session['role'] = user[7]
            return redirect(url_for('dashboard'))
        else:
            error = "Incorrect email or password. Please try again."
            return render_template('login.html', error=error)
    return render_template('login.html')



def get_role_name_by_id(role_id):
    # This function is used to retrieve the name of the role using role_id
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    cursor.execute("SELECT role_name FROM role WHERE role_id = ?", (role_id,))
    role_name = cursor.fetchone()[0]
    cursor.close()
    return role_name

def get_user_info(uid=None):
    # This function is used to retrieve user info
    
    if uid is not None:
        # Perform database query to retrieve user info based on uid
        user_info = fetch_user_info_from_database(uid)
        

    else:
        user_info = fetch_user_info_from_database(session['uid'])
    '''        
        user_info = {
            "uid": session['uid'],
            "f_name": session['f_name'],
            "l_name": session['l_name'],
            "dob": session['dob'],
            "address": session['address'],
            "email": session['email'],
            "password": session['password'],
            "role": session['role']
        }
    '''

    return user_info

def fetch_user_info_from_database(uid):

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    cursor.execute("""SELECT 
                   format('%08d', CAST(u.uid AS INTEGER)), 
                   u.fname, 
                   u.lname, 
                   u.dob, 
                   u.address, 
                   u.email, 
                   u.password, 
                   u.role FROM user u
                    WHERE u.uid = ?""", (uid,))
    user_info = cursor.fetchone()
    

    user_dict = {
        "uid": user_info[0],
        "f_name": user_info[1],
        "l_name": user_info[2],
        "dob": user_info[3],
        "address": user_info[4],
        "email": user_info[5],
        "password": user_info[6],
        "role": user_info[7]
    }

    if user_dict['role'] == "Student":
        cursor.execute("SELECT program, major FROM student WHERE uid = ?", (uid,))
        student_program, student_major = cursor.fetchone()
        user_dict.update({"program": student_program, "major": student_major})

    cursor.close()
    connection.close()
    return user_dict


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
  # Display the correct information for a logged in user
  # for now, "Welcome, f_name l_name" and "Role: "
  # TODO: LOOK OVER AFTER HTML PAGE
  if 'email' in session:
        fname = session['f_name']
        lname = session['l_name']
        role = session['role']

        user_info = get_user_info()

        if role == 'Admin':
            '''
            Has access to everything and must create the different types of users
            '''

            # System Admin has access to all. This is for later
            '''conn = sqlite3.connect('database.db')
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM users"
                )
            
            all_users = cursor.fetchall()
            conn.close()
            '''

            return render_template('admin_dashboard.html')
        
        elif role == 'GradSecretary':
            '''
            Has complete access to current student’s data.
            Note that they cannot create new users.
            '''

            # NOTE: This use 'render_template' because there is no '/gradsecretary_dashboard' route

            return render_template('gradsecretary_dashboard.html', user_info = user_info)
        
        elif role == 'Instructor':
            '''
            They can enter grades for the students in the courses they are teaching (i.e., 
            courses for which they are the instructor) only once. Only the GS can 
            override/change the grade.
            '''

            # Pass the fetched courses to the template
            return render_template('instructor_dashboard.html', user_info=user_info)
        
        elif role == 'Student':
            '''
            They can view their enrollment information (such as courses taken and grades) 
            and can register for courses (add/drop). They can update their personal 
            information (address, email etc.) but no other information.
            '''

            conn = sqlite3.connect('database.db')
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()

            cursor.execute("""
                SELECT DISTINCT
                    s.semester AS SEM,
                    s.year AS YEAR
                FROM 
                    enrollment e 
                JOIN 
                    schedule s ON e.crn = s.crn 
                WHERE 
                    e.student_uid = ?
                ORDER BY
                    s.year ASC,
                    CASE s.semester
                        WHEN 'Spring' THEN 1
                        WHEN 'Summer' THEN 2
                        WHEN 'Fall' THEN 3
                    END
            """, (session['uid'],))
            displayed_semesters = cursor.fetchall()


            if request.method == 'POST':
                semester_year = request.form.get('semester')
                year = semester_year[:4]
                semester = semester_year[4:]
                selected_semester = semester_year
            
            elif displayed_semesters:
                most_recent_semester = displayed_semesters[-1]
                semester = most_recent_semester["SEM"]
                year = most_recent_semester["YEAR"]
                selected_semester = str(year) + semester
            else:
                selected_semester = None
                semester = None
                year = None

            cursor.execute("""
                SELECT 
                    s.crn,
                    s.course_dept AS DEPT, 
                    s.course_num AS NUM, 
                    c.title AS TITLE, 
                    s.semester AS SEM, 
                    s.year AS YEAR,
                    s.schedule_day AS DAY, 
                    s.start_time AS START_TIME, 
                    s.end_time AS END_TIME,
                    fname || ' ' || lname AS INSTRUCTOR_NAME
                FROM 
                    enrollment e 
                JOIN 
                    schedule s ON e.crn = s.crn 
                JOIN 
                    course c ON
                        s.course_dept = c.department AND 
                        s.course_num = c.course_num 
                LEFT JOIN user u ON u.uid = s.instructor_id
                WHERE 
                    e.student_uid = ? AND
                    s.semester = ? AND
                    s.year = ?
            """, (session['uid'], semester, year))
            displayed_courses = cursor.fetchall()
            conn.close()

            return render_template('student_dashboard.html', 
                                   user_info = user_info, 
                                   displayed_courses = displayed_courses, 
                                   displayed_semesters = displayed_semesters, 
                                   selected_semester=selected_semester)
  
  return redirect(url_for('login'))


@app.route('/transcript')
def transcript():

    role = session['role']

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    
    if (role == 'GradSecretary' or role == 'Admin') :
        search_query = request.args.get('search_student', '')

        if search_query:
            # If a search query is provided, filter transcripts by uid
            cursor.execute("""
                SELECT 
                           student.uid, 
                           fname, 
                           lname, 
                           email, 
                           program,
                           major
                           FROM user 
                                JOIN student on user.uid = student.uid 
                           WHERE (student.uid || fname || lname || email || program || major LIKE ?)""", 
                ('%' + search_query + '%',)
                )
        else:
            # If no search query is provided, fetch all transcipts
            cursor.execute("SELECT student.uid, fname, lname, email, program, major FROM user JOIN student on user.uid = student.uid WHERE role = ?", ("Student",))
        
        students = cursor.fetchall()
        return render_template('transcript_list.html', students = students)

    else:
        
        # Redirect users to their own transcript detail page
        uid = session.get('uid') # I tried with .get to avoid KeyError
        return redirect(url_for('transcript_detail', uid = uid))


@app.route('/transcript/<int:uid>')
def transcript_detail(uid):

    if session['role'] == "Student":
        uid = session.get('uid')

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    user_info = get_user_info()
    student_info=get_user_info(uid)

    cursor.execute("""
        SELECT course_dept, schedule.course_num, title, credit, grade, semester, year
        FROM enrollment
        JOIN schedule ON enrollment.crn = schedule.crn
        JOIN course ON course.department = schedule.course_dept AND course.course_num = schedule.course_num
        WHERE student_uid = ?
        ORDER BY
            schedule.year ASC,
            CASE schedule.semester
                WHEN 'Spring' THEN 1
                WHEN 'Summer' THEN 2
                WHEN 'Fall' THEN 3
            END
    """, (uid,))
    transcript_details = cursor.fetchall()
    connection.close()

    # Group transcript details by semester
    grouped_transcript = {}
    for detail in transcript_details:
        semester = detail[-2]  # Assuming semester is the second-to-last element
        year = detail[-1]  # Assuming year is the last element
        semester_year = f"{semester} {year}"
        if semester_year not in grouped_transcript:
            grouped_transcript[semester_year] = []
        grouped_transcript[semester_year].append(detail)

    return render_template('transcript_detail.html', grouped_transcript=grouped_transcript, transcript_details=transcript_details, user_info = user_info, student_info = student_info)

@app.route('/transcript/<int:uid>/update_grade', methods=['GET', 'POST'])
def update_grade(uid):

    if (session['role'] != "GradSecretary" and session['role'] != "Admin"):
        return redirect(url_for('transcript_detail', uid = uid))

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    student_info = get_user_info(uid)

    cursor.execute("SELECT course_dept, schedule.course_num, title, credit, grade, enrollment.crn "
                   "FROM enrollment "
                   "join schedule on enrollment.crn = schedule.crn "
                   "join course on course.department = schedule.course_dept and course.course_num = schedule.course_num "
                   "where student_uid = ?", (uid,))
    transcript_details = cursor.fetchall()

    connection.close()

    if request.method == 'POST':
        grades = request.form.getlist('grades[]')
        crns = request.form.getlist('crn[]')

        # Connect to the database
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        
        # Loop through each grade and CRN pair
        for grade, crn in zip(grades, crns):
            # Execute an UPDATE statement to update the grade in the database
            cursor.execute("UPDATE enrollment SET grade = ? WHERE crn = ? AND student_uid = ?", (grade, crn, uid))
        
        # Commit the changes and close the connection
        connection.commit()
        connection.close()

        return redirect(url_for('transcript_detail', uid = uid))

    return render_template('update_grade.html', transcript_details=transcript_details, student_info = student_info)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        f_name = request.form['f_name']
        l_name = request.form['l_name']
        dob = request.form['dob']
        address = request.form['address']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']
        
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()

        try:
          cursor.execute(
              "INSERT INTO user(fname, lname, dob, address, email, password, role) "
              "VALUES (?, ?, ?, ?, ?, ?, ?)",
              (f_name, l_name, dob, address, email, password, role)
              )

        
          return redirect('/dashboard')
    
        except sqlite3.IntegrityError:
          error = "Email already exists. Please choose a different one."

          
        connection.commit()
        connection.close()

        return render_template('register.html', error=error)
    
    return render_template('register.html')


@app.route('/view_info/<int:uid>')
def view_info(uid):

    if (session['role'] != 'Admin'):
        uid = session['uid']

    current_user_info = get_user_info()

    user_info = get_user_info(uid)

    return render_template('view_info.html', current_user_info = current_user_info, user_info = user_info)

@app.route('/view_info')
def users_info():

    role = session['role']

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    search_query = request.args.get('search_user', '')

    if role == 'Admin':
        if search_query:
            # If a search query is provided, filter transcripts by uid
            cursor.execute("""
                SELECT uid, fname, lname, email, role
                FROM user 
                WHERE (uid || fname || lname || email LIKE ?)""", 
                ('%' + search_query + '%',)
                )
        else:
            # If no search query is provided, fetch all transcipts
            cursor.execute("""
                           SELECT uid, fname, lname, email, role
                           FROM user"""
                           )
        
        users = cursor.fetchall()
        return render_template('users.html', users = users)

    else:
        
        # Redirect users to their own info page
        uid = session.get('uid') # I tried with .get to avoid KeyError

    return redirect(url_for('view_info', uid = uid))

@app.route('/update_info/<int:uid>', methods=['GET', 'POST'])
def update_info(uid):



    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    user_info = get_user_info()

    if session['role'] == 'Admin':
        user_info = get_user_info(uid)

    if request.method == 'POST':
        f_name = request.form['f_name']
        l_name = request.form['l_name']
        dob = request.form['dob']
        address = request.form['address']
        email = request.form['email']
        password = request.form['password']

        uid = user_info['uid']

        if address == "None" or address.strip() == "":
            try:
                cursor.execute(
                        "UPDATE user "
                        "SET fname = ?, "
                        "lname = ?, "
                        "dob = ?, "
                        "address = NULL, "
                        "email = ?, "
                        "password = ?"
                        "WHERE uid = ?",
                        (f_name, l_name, dob, email, password, uid)
                        )
                connection.commit()
                connection.close()

            except sqlite3.IntegrityError:
                error = "Email already exists. Please choose a different one."
                connection.close()
                return render_template('change_info.html', user_info = user_info, error=error)

            return redirect('/logout')

        else:
            try:
                cursor.execute(
                        "UPDATE user "
                        "SET fname = ?, "
                        "lname = ?, "
                        "dob = ?, "
                        "address = ?, "
                        "email = ?, "
                        "password = ?"
                        "WHERE uid = ?",
                        (f_name, l_name, dob, address, email, password, uid)
                        )
                connection.commit()
                connection.close()

            except sqlite3.IntegrityError:
                error = "Email already exists. Please choose a different one."
                connection.close()
                return render_template('change_info.html', user_info = user_info, error=error)

            return redirect('/logout')
    
    return render_template('change_info.html', user_info = user_info)

@app.route('/add_drop', methods=['GET', 'POST'])
def add_drop():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  
    cursor = conn.cursor()

    #current_date = datetime.now()
    #current_month = current_date.month
    #current_year = current_date.year
    current_month = 4
    current_year = 2024

    if 1 <= current_month <= 5:
        current_semester = 'Spring'
    elif 6 <= current_month <= 8:
        current_semester = 'Summer'
    else:
        current_semester = 'Fall'


    if current_semester == 'Spring':
        next_semester = 'Summer ' + str(current_year)
        semester_after_next = 'Fall ' + str(current_year)
    elif current_semester == 'Summer':
        next_semester = 'Fall ' + str(current_year)
        semester_after_next = 'Spring ' + str(current_year + 1)
    else:
        next_semester = 'Spring ' + str(current_year + 1)
        semester_after_next = 'Summer ' + str(current_year + 1)

    current_semester = current_semester + ' ' + str(current_year)
    possible_semesters = [current_semester, next_semester, semester_after_next]


    if request.method == 'POST':
        selected_semester = request.form['semester']
    else:
        selected_semester = current_semester

    sem, year = selected_semester.split()

    cursor.execute("""
        SELECT s.crn, c.department, c.course_num, c.title, s.schedule_day, s.start_time, s.end_time
        FROM schedule s
        JOIN course c ON s.course_dept = c.department AND s.course_num = c.course_num
        WHERE s.semester = ? AND s.year = ?
        ORDER BY c.department, c.course_num
    """, (sem, year))
    addable_classes = cursor.fetchall()

    student_uid = session.get('uid')

    cursor.execute("""
        SELECT s.crn, c.department, c.course_num, c.title, s.schedule_day, s.start_time, s.end_time
        FROM enrollment e
        JOIN schedule s ON e.crn = s.crn
        JOIN course c ON s.course_dept = c.department AND s.course_num = c.course_num
        WHERE e.student_uid = ? AND e.grade = 'IP' AND s.semester = ? AND s.year = ?
        ORDER BY c.department, c.course_num
    """, (student_uid, sem, year))
    droppable_classes = cursor.fetchall()

    conn.close()
    return render_template('add_drop.html', 
                       addable_classes=addable_classes, 
                       droppable_classes=droppable_classes,
                       selected_semester=selected_semester,
                       possible_semesters=possible_semesters)

def check_before(p_sem, p_year, c_sem, c_year):
    semester_order = {'Spring': 0, 'Summer': 1, 'Fall': 2}

    p_sem_order = semester_order.get(p_sem, 0)
    c_sem_order = semester_order.get(c_sem, 0)

    if p_year < c_year or (p_year == c_year and p_sem_order < c_sem_order):
        return True
    else:
        return False

def has_prereqs(crn, uid):
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  
    cursor = conn.cursor()

    cursor.execute("""
        SELECT semester, year
        FROM schedule
        WHERE crn = ?
    """, (crn,))
    course_info = cursor.fetchone()
    course_semester = course_info['semester']
    course_year = course_info['year']

    cursor.execute("""
        SELECT p.prereq_dep, p.prereq_num
        FROM prereq p
        JOIN schedule s ON s.course_dept = p.course_dep AND s.course_num = p.course_num
        WHERE s.crn = ?
        ORDER BY p.prereq_dep, p.prereq_num
    """, (crn,))
    prereqs = cursor.fetchall()

    missing_prereqs = []  

    for prereq in prereqs:
        prereq_dep = prereq['prereq_dep']
        prereq_num = prereq['prereq_num']
        cursor.execute("""
            SELECT s.semester, s.year
            FROM enrollment e
            JOIN schedule s ON e.crn = s.crn
            WHERE e.student_uid = ? AND s.course_dept = ? AND s.course_num = ?
        """, (uid, prereq_dep, prereq_num))
        result = cursor.fetchone()
        if not result or not check_before(result['semester'], result['year'], course_semester, course_year):
            missing_prereqs.append(f"{prereq_dep} {prereq_num}")

    conn.close()

    if missing_prereqs:
        flash(f"You have not completed the following prerequisite courses for this class: {', '.join(missing_prereqs)}", 'error')
        return False
    else:
        return True


def phd_check(crn, student_uid):
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT program
        FROM student
        WHERE uid = ?
    """, (student_uid,))
    program = cursor.fetchone()['program']

    if program == 'PhD':
        cursor.execute("""
            SELECT course_num
            FROM schedule
            WHERE crn = ?
        """, (crn,))
        course_num = cursor.fetchone()['course_num']
        if course_num < 6000:
            flash("PhD students cannot add courses with a course number less than 6000.", 'error')
            conn.close()
            return False
        else:
            conn.close()
            return True
    else:
        conn.close()
        return True

def credit_check(crn, student_uid):
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  
    cursor = conn.cursor()

    max_credit_limit = 18

    cursor.execute("""
        SELECT c.credit
        FROM schedule s
        JOIN course c ON s.course_dept = c.department AND s.course_num = c.course_num
        WHERE s.crn = ?
    """, (crn,))
    course_credit = cursor.fetchone()['credit']

    cursor.execute("""
        SELECT IFNULL(SUM(c.credit), 0) AS total_credits
        FROM enrollment e
        JOIN schedule s ON e.crn = s.crn
        JOIN course c ON s.course_dept = c.department AND s.course_num = c.course_num
        WHERE e.student_uid = ?
        """, (student_uid,))
    total_taken_credits = cursor.fetchone()['total_credits']

    conn.close()

    if int(total_taken_credits) + course_credit <= max_credit_limit:
        return True
    else:
        flash('Credit limit exceeded', 'error')
        return False

def schedule_check(crn, student_uid):
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  
    cursor = conn.cursor()

    cursor.execute("SELECT schedule_day, start_time, end_time, semester, year, course_dept, course_num FROM schedule WHERE crn = ?", (crn,))
    new_class = cursor.fetchone()

    cursor.execute("""
        SELECT s.start_time, s.end_time, s.course_dept, s.course_num
        FROM enrollment e
        JOIN schedule s ON e.crn = s.crn
        WHERE e.student_uid = ? AND s.semester = ? AND s.year = ? AND s.schedule_day = ?
        """, (student_uid, new_class['semester'], new_class['year'], new_class['schedule_day']))
    student_enrollments = cursor.fetchall()
    for enrollment in student_enrollments:
        existing_start_time = enrollment['start_time']
        existing_end_time = enrollment['end_time']
        conflicting_class_dept = enrollment['course_dept']
        conflicting_class_num = enrollment['course_num']

        result = existing_start_time <= new_class['start_time'] <= existing_end_time or new_class['start_time'] <= existing_start_time <= new_class['end_time']
        if result:
            conn.close()
            flash(f'The selected class conflicts with your existing schedule. Please choose a different class or adjust your schedule. Conflict with class {conflicting_class_dept} {conflicting_class_num}.', 'error') 
            return False
    
    conn.close()
    return True

        
    conn.close()
    return True

@app.route('/add_class', methods=['POST'])
def add_class():
    crn = request.form.get('crn')
    student_uid = session.get('uid')  
    
    if (has_prereqs(crn, student_uid) and phd_check(crn, student_uid) and credit_check(crn, student_uid) and schedule_check(crn, student_uid)):
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO enrollment (student_uid, crn) VALUES (?, ?)", (student_uid, crn))
            conn.commit()
            flash('Class added successfully', 'success')
        except sqlite3.IntegrityError as e:
            flash('Already enrolled in course', 'error')
        finally:
            conn.close()
    
    return redirect(url_for('add_drop'))

@app.route('/drop_class', methods=['POST'])
def drop_class():
    crn = request.form.get('crn')
    student_uid = session.get('uid') 
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM enrollment WHERE student_uid = ? AND crn = ?", (student_uid, crn))
        conn.commit()
        flash('Class dropped successfully', 'success')  # Flash success message
    except sqlite3.Error as e:
        print("Error dropping course:", e)
        flash('Error dropping class', 'error')  # Flash error message
    finally:
        conn.close()
    
    return redirect(url_for('add_drop'))

@app.route('/add_user', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        # Extract form data
        fname = request.form['fname']
        lname = request.form['lname']
        dob = request.form['dob']
        address = request.form['address']
        email = request.form['email']
        password = request.form['password']  
        role = request.form['role']

        if not address:
            address = None

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        try:
            cursor.execute("""INSERT INTO user (fname, lname, dob, address, email, password, role)
                          VALUES (?, ?, ?, ?, ?, ?, ?)""", (fname, lname, dob, address, email, password, role))
        
        
            uid = cursor.lastrowid  
            if role == 'Student':
                program = request.form.get('program', 'Master\'s')  
                cursor.execute("""INSERT INTO student (uid, program)
                                VALUES (?, ?)""", (uid, program))
            
        except sqlite3.IntegrityError:
          error = "Email already exists. Please choose a different one."
          return render_template('add_user.html',error=error)
        conn.commit()
        conn.close()

        return redirect(url_for('dashboard'))
    
    return render_template('add_user.html')

@app.route('/enter_grades/<int:crn>', methods=['GET', 'POST'])
def enter_grades(crn):
    if 'uid' in session and (session['role'] == 'Instructor' or session['role'] == 'Admin'):
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        if request.method == 'POST':
            grades = request.form.getlist('grade')
            student_uids = request.form.getlist('student_uid')
            for student_uid, grade in zip(student_uids, grades):
                cursor.execute("""
                    SELECT grade FROM enrollment WHERE student_uid = ? AND crn = ?
                """, (student_uid, crn))
                existing_grade = cursor.fetchone()
                
                if existing_grade is None or existing_grade[0] == 'IP':  # Allowing update if grade is 'IP'
                    cursor.execute("""
                        INSERT INTO enrollment (student_uid, crn, grade) VALUES (?, ?, ?)
                        ON CONFLICT(student_uid, crn) DO UPDATE SET grade = excluded.grade
                    """, (student_uid, crn, grade))
 
                    
            conn.commit()

            return redirect(url_for('enter_grades', crn=crn))  # Assuming this is the correct route name for the instructor dashboard
        else:
            cursor.execute("""
                SELECT u.uid, u.fname, u.lname, e.grade
                FROM enrollment e
                JOIN user u ON e.student_uid = u.uid
                WHERE e.crn = ?
            """, (crn,))
            students = cursor.fetchall()

        conn.close()
        return render_template('enter_grades.html', students=students, crn=crn)
    else:
        return redirect(url_for('login'))

@app.route('/classes', methods=['GET', 'POST'])
def classes():

    role = session['role']

    if (role != "Admin" and role != "Instructor"):
        return redirect('/logout')
    
    uid = session['uid']

    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    if role == "Instructor":
        cursor.execute("""
                SELECT DISTINCT
                    s.semester AS SEM,
                    s.year AS YEAR
                FROM 
                    schedule s
                WHERE instructor_id = ? 
                ORDER BY
                    s.year ASC,
                    CASE s.semester
                        WHEN 'Spring' THEN 1
                        WHEN 'Summer' THEN 2
                        WHEN 'Fall' THEN 3
                    END
            """,(uid,))
    else:
        cursor.execute("""
                    SELECT DISTINCT
                        s.semester AS SEM,
                        s.year AS YEAR
                    FROM 
                        schedule s
                    
                    ORDER BY
                        s.year ASC,
                        CASE s.semester
                            WHEN 'Spring' THEN 1
                            WHEN 'Summer' THEN 2
                            WHEN 'Fall' THEN 3
                        END
                """)
    displayed_semesters = cursor.fetchall()

    if request.method == 'POST':
        semester_year = request.form.get('semester')
        year = semester_year[:4]
        semester = semester_year[4:]
        selected_semester = semester_year
    else:
        semester_year = request.args.get('semester')
        if semester_year:
            year = semester_year[:4]
            semester = semester_year[4:]
            selected_semester = semester_year
        elif displayed_semesters:
            most_recent_semester = displayed_semesters[-1]
            semester = most_recent_semester[0]
            year = most_recent_semester[1]
            selected_semester = str(year) + semester
        else:
            selected_semester = None
            semester = None
            year = None

    search_query = request.args.get('search_class', '')
    if search_query:
        # If a search query is provided, filter classes by CRN
        if role == "Instructor":
            cursor.execute(
            """
                SELECT 
                    s.crn, 
                    c.department, 
                    c.course_num, 
                    c.title, 
                    s.schedule_day, 
                    s.start_time, 
                    s.end_time 
                FROM schedule s 
                JOIN course c ON s.course_dept = c.department 
                AND s.course_num = c.course_num 
                WHERE
                    instructor_id = ? AND
                    s.semester = ? AND
                    s.year = ? AND 
                    (s.crn || c.department || c.course_num || (c.department || ' ' || c.course_num) || c.title LIKE ?)
            """, 
            (uid, semester, year,'%' + search_query + '%',))
        else:
            cursor.execute(
                """
                    SELECT 
                        s.crn, 
                        c.department, 
                        c.course_num, 
                        c.title, 
                        s.schedule_day, 
                        s.start_time, 
                        s.end_time,
                        fname || ' ' || lname  
                    FROM schedule s 
                    JOIN course c ON s.course_dept = c.department 
                    INNER JOIN user u ON u.uid = instructor_id
                    AND s.course_num = c.course_num 
                    WHERE
                        s.semester = ? AND
                        s.year = ? AND 
                        (s.crn || c.department || c.course_num || (c.department || ' ' || c.course_num) || c.title LIKE ?)
                """, 
                (semester, year,'%' + search_query + '%',))
        
    else:
        if role == "Instructor":
            cursor.execute(
            """
                SELECT 
                    s.crn, 
                    c.department, 
                    c.course_num, 
                    c.title, 
                    s.schedule_day, 
                    s.start_time, 
                    s.end_time 
                FROM schedule s 
                JOIN course c ON s.course_dept = c.department 
                AND s.course_num = c.course_num 
                WHERE
                    instructor_id = ? AND
                    s.semester = ? AND
                    s.year = ?
            """, 
            (uid, semester, year,))

        else:
            cursor.execute(
                """
                    SELECT 
                        s.crn, 
                        c.department, 
                        c.course_num, 
                        c.title, 
                        s.schedule_day, 
                        s.start_time, 
                        s.end_time,
                        fname || ' ' || lname 
                    FROM schedule s 
                    JOIN course c ON s.course_dept = c.department 
                    AND s.course_num = c.course_num
                    LEFT JOIN user u ON u.uid = instructor_id
                    WHERE
                        s.semester = ? AND
                        s.year = ?
                """,
                (semester, year))

    
    displayed_courses = cursor.fetchall()

    connection.close()


    return render_template('classes.html', 
                           displayed_courses = displayed_courses, 
                           displayed_semesters = displayed_semesters, 
                           selected_semester=selected_semester)
   
@app.route('/logout', methods=['GET', 'POST'])
def logout():
  session.pop('uid', None)
  session.pop('fname', None)
  session.pop('lname', None)
  session.pop('dob', None)
  session.pop('address', None)
  session.pop('email', None)
  session.pop('password', None)
  session.pop('role', None)

  return redirect(url_for('login'))

app.run(debug=True, port=8080)
