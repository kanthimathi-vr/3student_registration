# app.py
from flask import Flask, render_template, redirect, url_for, flash
from extensions import db
from forms import RegistrationForm
from utils import init_mail, send_email, send_sms
from datetime import datetime

# ----------------- App Initialization ---------------- #
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///student_admission.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
init_mail(app)

# ----------------- Import models ---------------- #
from models import Student

# ----------------- Create database tables safely ---------------- #
with app.app_context():
    db.create_all()

# ----------------- Routes ---------------- #

@app.route('/')
def index():
    return render_template('index.html', body_class='home-page-body')

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        student = Student(
            name=form.name.data,
            email=form.email.data,
            phone=form.phone.data,
            course=form.course.data,
            applied_on=datetime.now(),
            status='Pending'
        )
        with app.app_context():
            db.session.add(student)
            db.session.commit()
            # Notifications
            send_email(student.email, "Registration Received",
                       f"Dear {student.name}, your application is received and pending approval.")
            send_sms(student.phone, f"Dear {student.name}, your registration is received. Status: Pending")

        flash('Registration successful! You will be notified after admin approval.', 'success')
        return redirect(url_for('success'))
    return render_template('register.html', form=form)

@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/admin')
def admin():
    with app.app_context():
        students = Student.query.order_by(Student.applied_on.desc()).all()
    return render_template('admin.html', students=students)

@app.route('/approve/<int:id>')
def approve(id):
    with app.app_context():
        student = Student.query.get_or_404(id)
        student.status = 'Approved'
        db.session.commit()
        send_email(student.email, "Application Approved",
                   f"Congratulations {student.name}, your application is approved!")
        send_sms(student.phone, f"Hi {student.name}, your application has been approved!")
    flash(f"{student.name}'s application approved!", 'success')
    return redirect(url_for('admin'))

@app.route('/reject/<int:id>')
def reject(id):
    with app.app_context():
        student = Student.query.get_or_404(id)
        student.status = 'Rejected'
        db.session.commit()
        send_email(student.email, "Application Rejected",
                   f"Hello {student.name}, unfortunately your application is rejected.")
        send_sms(student.phone, f"Hi {student.name}, your application has been rejected.")
    flash(f"{student.name}'s application rejected.", 'danger')
    return redirect(url_for('admin'))

# ----------------- Run App ---------------- #
if __name__ == '__main__':
    app.run(debug=True)
