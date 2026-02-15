from flask import Flask

app = Flask(__name__)

@app.route('/f1')
def f1():
    return "welcome to flask sessions"

@app.route('/f2')
def f2():
    return "hello world"

if __name__ == '__main__':
    app.run()

