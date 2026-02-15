from flask import Flask,redirect,url_for

app = Flask(__name__)

@app.route('/admin')
def admin():
    return "<h2>admin page</h2>"

@app.route('/employee')
def employee():
    return "<h2>employee page</h2>"

@app.route('/student')
def student():
    return "<h2>student page</h2>"

@app.route('/user/<name>')
def user_request(name):
    if name == 'admin':
        return redirect(url_for('admin')) 
    if name == 'employee':
        return redirect(url_for('employee'))
    if name == 'student':
        return redirect(url_for('student'))


if __name__ == '__main__':
    app.run()