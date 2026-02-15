from flask import Flask,render_template,request,flash,redirect,url_for

app = Flask(__name__)

app.secret_key  = 'xyz'

@app.route('/home')
def home():
    return render_template('index1.html')

@app.route('/login', methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        if request.form['password'] != 'mohan':
            error = "invalid password"
        else:
            flash("you are successfuly logged in")
            return redirect(url_for('home'))
    return render_template('login3.html', error=error)



if __name__ == '__main__':
    app.run()