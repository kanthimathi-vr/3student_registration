# forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email, Length

class RegistrationForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone Number', validators=[DataRequired(), Length(min=10, max=15)])
    course = SelectField('Course', choices=[
        ('BSc CS', 'BSc CS'),
        ('BSc IT', 'BSc IT'),
        ('BCom', 'BCom'),
        ('BA', 'BA')
    ], validators=[DataRequired()])
    submit = SubmitField('Register')
