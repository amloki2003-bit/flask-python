from flask import Flask,request,flash,url_for,redirect,render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///employees.sqlite3'
app.config['SECRET_KEY'] = 'secret key'

db = SQLAlchemy(app)

class Employees(db.Model):
    id = db.Column('employee_id',db.Integer,primary_key=True)
    name = db.Column(db.String(50))
    salary = db.Column(db.Float(50))
    age = db.Column(db.String(50))
    pin = db.Column(db.String(50))

    def __init__(self,name,salary,age,pin):
        self.name = name
        self.salary = salary
        self.age = age
        self.pin = pin


@app.route('/')
def list_employees():
    return render_template('list_employees.html',Employees = Employees.query.all())


@app.route('/add',methods = ['GET','POST'])
def add_employee():
    if request.method == 'POST':
        if not request.form['name'] or not request.form['salary'] or not request.form['age'] or not request.form['pin']:
            flash("please enter all the fields")
        else:
            employee =  Employees(request.form['name'],request.form['salary'],request.form['age'],request.form['pin'])
            db.session.add(employee)
            db.session.commit()
            flash("Record added successfully")
            return redirect(url_for('list_employees'))
    return render_template('add1.html')


with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run()