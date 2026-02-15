from flask import Flask,request

app = Flask(__name__)

@app.route('/login',methods = ['GET'])
def login():
    username =request.args.get('username')
    password =request.args.get('password')
    if username == 'mohan' and password == 'mohan':
        return "welcome %s"%username
    else:
        return "<h2>invalid username or password</h2>"

if __name__ == '__main__':
    app.run()