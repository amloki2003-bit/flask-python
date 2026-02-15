from wtforms import *

class ContactForm(Form):
    name = StringField("Candidate Name",[validators.data_required("Please enter your name.")])
    Gender = RadioField('Gender', choices=[('M', 'Male'), ('F', 'Female')])
    Address = TextAreaField("Address")
    email = StringField("Email",[validators.data_required("Please enter your email address."),
   validators.Email("Please enter your email address.")])
    Age = IntegerField("Age")
    language = SelectField('Programming Languages', choices=[('C', 'C'), ('py', 'Python')])
    submit = SubmitField("Submit")
