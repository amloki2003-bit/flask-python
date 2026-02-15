from flask import Flask,render_template

app = Flask(__name__)

@app.route('/f1/<name>')
def f1(name):
    return render_template("index.html",nm=name)

if __name__ == '__main__':
    app.run()