from flask import Flask,make_response,session,render_template

app = Flask(__name__)

app.secret_key = "abc"

@app.route('/')
def home():
    response = make_response("<h3>session variable is set, <a href='/get'>Get Variable</a></h3>")
    session['key'] = 'hyderabad'
    return response

@app.route('/get')
def get_session():
    if 'key' in session:
        session_data = session['key']
        return render_template('getsession.html', session_data = session_data)

if __name__ == '__main__':
    app.run()