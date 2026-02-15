from flask import Flask,make_response

app = Flask(__name__)


@app.route('/set')
def set_cookie():
    response = make_response("<h2>Cookie has set</h2>")
    response.set_cookie("name","durgasoft")
    return response

if __name__ == '__main__':
    app.run()
