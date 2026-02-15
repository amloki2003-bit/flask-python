from flask import Flask

app = Flask(__name__)

@app.route('/home/<name>')
def home(name):
    return "welcome"+" "+name

@app.route('/f1/<int:age>')
def f1(age):
    # return "age=%d"%age
    return "age=%i"%age

if __name__ == '__main__':
    app.run()