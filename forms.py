from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, Length

class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email(), Length(max=50)], description="Your school email address")
    password = PasswordField('Password', validators=[InputRequired(), Length(min=3, max=100)])
    submit = SubmitField('Register')
    username = StringField('Username', validators=[InputRequired()])

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email(), Length(max=50)])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=3, max=100)])
    submit = SubmitField('Login')