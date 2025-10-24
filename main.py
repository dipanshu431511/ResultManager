import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_cors import CORS
from datetime import datetime
from database import db

app = Flask(__name__)
CORS(app)

app.secret_key = os.environ.get("FLASK_SECRET_KEY") or "result-management-secret-key-2024"
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

LANGUAGES = {
    'en': 'English',
    'hi': 'हिंदी',
    'mr': 'मराठी',
    'gu': 'ગુજરાતી'
}

TRANSLATIONS = {
    'en': {
        'app_name': 'Result Management System',
        'login': 'Login',
        'logout': 'Logout',
        'username': 'Username',
        'password': 'Password',
        'email': 'Email',
        'full_name': 'Full Name',
        'role': 'Role',
        'admin': 'Admin',
        'teacher': 'Teacher',
        'student': 'Student',
        'dashboard': 'Dashboard',
        'schools': 'Schools',
        'users': 'Users',
        'results': 'Results',
        'upload_result': 'Upload Result',
        'view_results': 'View Results',
        'school_name': 'School Name',
        'school_code': 'School Code',
        'add_school': 'Add School',
        'add_user': 'Add User',
        'exam_name': 'Exam Name',
        'class': 'Class',
        'roll_number': 'Roll Number',
        'subject': 'Subject',
        'marks_obtained': 'Marks Obtained',
        'total_marks': 'Total Marks',
        'grade': 'Grade',
        'remarks': 'Remarks',
        'submit': 'Submit',
        'welcome': 'Welcome',
        'select_language': 'Select Language',
        'address': 'Address',
        'contact': 'Contact',
        'exam_date': 'Exam Date',
        'percentage': 'Percentage',
        'actions': 'Actions',
        'edit': 'Edit',
        'delete': 'Delete',
        'view': 'View',
        'my_results': 'My Results',
        'manage_schools': 'Manage Schools',
        'manage_users': 'Manage Users',
    },
    'hi': {
        'app_name': 'परिणाम प्रबंधन प्रणाली',
        'login': 'लॉगिन',
        'logout': 'लॉगआउट',
        'username': 'उपयोगकर्ता नाम',
        'password': 'पासवर्ड',
        'email': 'ईमेल',
        'full_name': 'पूरा नाम',
        'role': 'भूमिका',
        'admin': 'व्यवस्थापक',
        'teacher': 'शिक्षक',
        'student': 'छात्र',
        'dashboard': 'डैशबोर्ड',
        'schools': 'विद्यालय',
        'users': 'उपयोगकर्ता',
        'results': 'परिणाम',
        'upload_result': 'परिणाम अपलोड करें',
        'view_results': 'परिणाम देखें',
        'school_name': 'विद्यालय का नाम',
        'school_code': 'विद्यालय कोड',
        'add_school': 'विद्यालय जोड़ें',
        'add_user': 'उपयोगकर्ता जोड़ें',
        'exam_name': 'परीक्षा का नाम',
        'class': 'कक्षा',
        'roll_number': 'रोल नंबर',
        'subject': 'विषय',
        'marks_obtained': 'प्राप्त अंक',
        'total_marks': 'कुल अंक',
        'grade': 'ग्रेड',
        'remarks': 'टिप्पणी',
        'submit': 'जमा करें',
        'welcome': 'स्वागत है',
        'select_language': 'भाषा चुनें',
        'address': 'पता',
        'contact': 'संपर्क',
        'exam_date': 'परीक्षा की तारीख',
        'percentage': 'प्रतिशत',
        'actions': 'कार्यवाही',
        'edit': 'संपादित करें',
        'delete': 'हटाएं',
        'view': 'देखें',
        'my_results': 'मेरे परिणाम',
        'manage_schools': 'विद्यालय प्रबंधित करें',
        'manage_users': 'उपयोगकर्ता प्रबंधित करें',
    },
    'mr': {
        'app_name': 'निकाल व्यवस्थापन प्रणाली',
        'login': 'लॉगिन',
        'logout': 'लॉगआउट',
        'username': 'वापरकर्तानाव',
        'password': 'पासवर्ड',
        'email': 'ईमेल',
        'full_name': 'पूर्ण नाव',
        'role': 'भूमिका',
        'admin': 'प्रशासक',
        'teacher': 'शिक्षक',
        'student': 'विद्यार्थी',
        'dashboard': 'डॅशबोर्ड',
        'schools': 'शाळा',
        'users': 'वापरकर्ते',
        'results': 'निकाल',
        'upload_result': 'निकाल अपलोड करा',
        'view_results': 'निकाल पहा',
        'school_name': 'शाळेचे नाव',
        'school_code': 'शाळा कोड',
        'add_school': 'शाळा जोडा',
        'add_user': 'वापरकर्ता जोडा',
        'exam_name': 'परीक्षेचे नाव',
        'class': 'वर्ग',
        'roll_number': 'रोल नंबर',
        'subject': 'विषय',
        'marks_obtained': 'प्राप्त गुण',
        'total_marks': 'एकूण गुण',
        'grade': 'श्रेणी',
        'remarks': 'शेरा',
        'submit': 'सबमिट करा',
        'welcome': 'स्वागत आहे',
        'select_language': 'भाषा निवडा',
        'address': 'पत्ता',
        'contact': 'संपर्क',
        'exam_date': 'परीक्षेची तारीख',
        'percentage': 'टक्केवारी',
        'actions': 'क्रिया',
        'edit': 'संपादित करा',
        'delete': 'हटवा',
        'view': 'पहा',
        'my_results': 'माझे निकाल',
        'manage_schools': 'शाळा व्यवस्थापित करा',
        'manage_users': 'वापरकर्ते व्यवस्थापित करा',
    },
    'gu': {
        'app_name': 'પરિણામ વ્યવસ્થાપન સિસ્ટમ',
        'login': 'લૉગિન',
        'logout': 'લૉગઆઉટ',
        'username': 'વપરાશકર્તા નામ',
        'password': 'પાસવર્ડ',
        'email': 'ઈમેલ',
        'full_name': 'પૂરું નામ',
        'role': 'ભૂમિકા',
        'admin': 'એડમિન',
        'teacher': 'શિક્ષક',
        'student': 'વિદ્યાર્થી',
        'dashboard': 'ડૅશબોર્ડ',
        'schools': 'શાળાઓ',
        'users': 'વપરાશકર્તાઓ',
        'results': 'પરિણામો',
        'upload_result': 'પરિણામ અપલોડ કરો',
        'view_results': 'પરિણામો જુઓ',
        'school_name': 'શાળાનું નામ',
        'school_code': 'શાળા કોડ',
        'add_school': 'શાળા ઉમેરો',
        'add_user': 'વપરાશકર્તા ઉમેરો',
        'exam_name': 'પરીક્ષાનું નામ',
        'class': 'વર્ગ',
        'roll_number': 'રોલ નંબર',
        'subject': 'વિષય',
        'marks_obtained': 'મેળવેલ ગુણ',
        'total_marks': 'કુલ ગુણ',
        'grade': 'ગ્રેડ',
        'remarks': 'ટિપ્પણી',
        'submit': 'સબમિટ કરો',
        'welcome': 'સ્વાગત છે',
        'select_language': 'ભાષા પસંદ કરો',
        'address': 'સરનામું',
        'contact': 'સંપર્ક',
        'exam_date': 'પરીક્ષાની તારીખ',
        'percentage': 'ટકાવારી',
        'actions': 'ક્રિયાઓ',
        'edit': 'સંપાદિત કરો',
        'delete': 'કાઢી નાખો',
        'view': 'જુઓ',
        'my_results': 'મારા પરિણામો',
        'manage_schools': 'શાળાઓ સંચાલિત કરો',
        'manage_users': 'વપરાશકર્તાઓ સંચાલિત કરો',
    }
}

@login_manager.user_loader
def load_user(user_id):
    from models import User
    return User.query.get(int(user_id))

def get_lang():
    return session.get('lang', 'hi')

def t(key):
    lang = get_lang()
    return TRANSLATIONS.get(lang, TRANSLATIONS['hi']).get(key, key)

@app.context_processor
def inject_translations():
    return dict(t=t, lang=get_lang(), languages=LANGUAGES)

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/set_language/<lang>')
def set_language(lang):
    if lang in LANGUAGES:
        session['lang'] = lang
    return redirect(request.referrer or url_for('index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        from models import User
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash(f'{t("welcome")}, {user.full_name}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    from models import School, User, Result
    
    stats = {}
    if current_user.role == 'admin':
        stats['schools'] = School.query.count()
        stats['users'] = User.query.count()
        stats['results'] = Result.query.count()
    elif current_user.role == 'teacher':
        stats['students'] = User.query.filter_by(school_id=current_user.school_id, role='student').count()
        stats['results'] = Result.query.filter_by(school_id=current_user.school_id).count()
    elif current_user.role == 'student':
        stats['my_results'] = Result.query.filter_by(student_id=current_user.id).count()
    
    return render_template('dashboard.html', stats=stats)

@app.route('/schools', methods=['GET', 'POST'])
@login_required
def schools():
    if current_user.role != 'admin':
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    from models import School
    
    if request.method == 'POST':
        name = request.form.get('name')
        code = request.form.get('code')
        address = request.form.get('address')
        contact = request.form.get('contact')
        email = request.form.get('email')
        
        school = School(name=name, code=code, address=address, contact=contact, email=email)
        db.session.add(school)
        db.session.commit()
        flash('School added successfully', 'success')
        return redirect(url_for('schools'))
    
    all_schools = School.query.all()
    return render_template('schools.html', schools=all_schools)

@app.route('/users', methods=['GET', 'POST'])
@login_required
def users():
    if current_user.role == 'student':
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    from models import User, School
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        full_name = request.form.get('full_name')
        role = request.form.get('role')
        school_id = request.form.get('school_id')
        roll_number = request.form.get('roll_number')
        class_name = request.form.get('class_name')
        
        if role == 'admin' and current_user.role != 'admin':
            flash('Only admins can create admin accounts', 'error')
            return redirect(url_for('users'))
        
        if current_user.role == 'teacher' and role not in ['student', 'teacher']:
            flash('Teachers can only create student or teacher accounts', 'error')
            return redirect(url_for('users'))
        
        if current_user.role == 'teacher':
            school_id = str(current_user.school_id)
        
        user = User(username=username, email=email, full_name=full_name, role=role, 
                   school_id=school_id if school_id else None,
                   roll_number=roll_number, class_name=class_name)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('User added successfully', 'success')
        return redirect(url_for('users'))
    
    if current_user.role == 'admin':
        all_users = User.query.all()
        schools_list = School.query.all()
    else:
        all_users = User.query.filter_by(school_id=current_user.school_id).all()
        schools_list = [current_user.school]
    
    return render_template('users.html', users=all_users, schools=schools_list)

@app.route('/upload_result', methods=['GET', 'POST'])
@login_required
def upload_result():
    if current_user.role not in ['teacher', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    from models import Result, User, School
    
    if request.method == 'POST':
        student_username = request.form.get('student_username')
        exam_name = request.form.get('exam_name')
        class_name = request.form.get('class_name')
        roll_number = request.form.get('roll_number')
        subject = request.form.get('subject')
        marks_obtained = request.form.get('marks_obtained')
        total_marks = request.form.get('total_marks')
        grade = request.form.get('grade')
        remarks = request.form.get('remarks')
        exam_date = request.form.get('exam_date')
        
        student = User.query.filter_by(username=student_username, role='student').first()
        
        if not student:
            flash('Student not found', 'error')
            return redirect(url_for('upload_result'))
        
        if current_user.role == 'teacher' and student.school_id != current_user.school_id:
            flash('You can only upload results for students from your school', 'error')
            return redirect(url_for('upload_result'))
        
        result = Result(
            student_id=student.id,
            school_id=student.school_id,
            exam_name=exam_name,
            class_name=class_name,
            roll_number=roll_number,
            subject=subject,
            marks_obtained=int(marks_obtained),
            total_marks=int(total_marks),
            grade=grade,
            remarks=remarks,
            exam_date=datetime.strptime(exam_date, '%Y-%m-%d') if exam_date else None,
            uploaded_by=current_user.id
        )
        db.session.add(result)
        db.session.commit()
        flash('Result uploaded successfully', 'success')
        return redirect(url_for('upload_result'))
    
    if current_user.role == 'admin':
        students = User.query.filter_by(role='student').all()
    else:
        students = User.query.filter_by(school_id=current_user.school_id, role='student').all()
    
    return render_template('upload_result.html', students=students)

@app.route('/view_results')
@login_required
def view_results():
    from models import Result
    
    if current_user.role == 'student':
        results = Result.query.filter_by(student_id=current_user.id).all()
    elif current_user.role == 'teacher':
        results = Result.query.filter_by(school_id=current_user.school_id).all()
    else:
        results = Result.query.all()
    
    return render_template('view_results.html', results=results)

@app.route('/delete_school/<int:school_id>', methods=['POST'])
@login_required
def delete_school(school_id):
    if current_user.role != 'admin':
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    from models import School
    school = School.query.get_or_404(school_id)
    db.session.delete(school)
    db.session.commit()
    flash('School deleted successfully', 'success')
    return redirect(url_for('schools'))

@app.route('/delete_user/<int:user_id>', methods=['POST'])
@login_required
def delete_user(user_id):
    if current_user.role not in ['admin', 'teacher']:
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    if user_id == current_user.id:
        flash('You cannot delete your own account', 'error')
        return redirect(url_for('users'))
    
    from models import User
    user = User.query.get_or_404(user_id)
    
    if user.role == 'admin' and current_user.role != 'admin':
        flash('Only admins can delete admin users', 'error')
        return redirect(url_for('users'))
    
    if current_user.role == 'teacher' and user.school_id != current_user.school_id:
        flash('Access denied', 'error')
        return redirect(url_for('users'))
    
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully', 'success')
    return redirect(url_for('users'))

@app.route('/delete_result/<int:result_id>', methods=['POST'])
@login_required
def delete_result(result_id):
    if current_user.role not in ['admin', 'teacher']:
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    from models import Result
    result = Result.query.get_or_404(result_id)
    
    if current_user.role == 'teacher' and result.school_id != current_user.school_id:
        flash('Access denied', 'error')
        return redirect(url_for('view_results'))
    
    db.session.delete(result)
    db.session.commit()
    flash('Result deleted successfully', 'success')
    return redirect(url_for('view_results'))

@app.route('/init_db')
@login_required
def init_db():
    if current_user.role != 'admin':
        flash('Access denied', 'error')
        return redirect(url_for('dashboard'))
    
    import models
    db.create_all()
    
    return jsonify({'message': 'Database initialized successfully!'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
