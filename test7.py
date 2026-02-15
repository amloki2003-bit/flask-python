from flask import Flask,render_template

app = Flask(__name__)


@app.route('/')
def f1():
    return render_template('static.html')

if __name__ == '__main__':
    app.run()