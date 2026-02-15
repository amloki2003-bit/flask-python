from flask import Flask,render_template

app = Flask(__name__)


@app.route('/display/<int:num>')
def display(num):
    return render_template('display.html',n = num)

@app.route('/')
def get_data():
    names = ["mohan","kishore","madhav","vamshi","kiran"]
    return render_template('get_data.html',names = names)

if __name__ == '__main__':
    app.run()