from flask import Flask,redirect,request,make_response,url_for,render_template

app = Flask(__name__)

@app.route('/error')
def error():
    return "<p><strong>Enter correct password</strong></p>"

@app.route('/')
def login():
    return render_template("login1.html")


@app.route('/success', methods=['POST'])
def success():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']

        if password == "mohan":
           response = make_response(render_template('success.html'))
           response.set_cookie('email', email)
           return response
        else:
            return redirect(url_for('error'))

@app.route('/viewprofile')
def profile():
    email = request.cookies.get('email')
    response = make_response(render_template('profile.html', email=email))
    return response

if __name__ == "__main__":
    app.run()

