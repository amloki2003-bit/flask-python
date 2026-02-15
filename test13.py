from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def upload():
    return render_template("fileupload.html")

@app.route('/success', methods=['POST'])
def success():
    if request.method == 'POST':
        f = request.files['file']
        f.save(f.filename)
        return render_template("success2.html", name=f.filename)


if __name__ == '__main__':
    app.run()
