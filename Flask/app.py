from flask import Flask, request

app = Flask(__name__)

# routes

@app.route('/')

def index():
    return "Hello World"

@app.route('/about')

def About_us():
    return "About us"


@app.route('/greet/<name>')
def greet(name):
    return f"Hello {name}"


@app.route('/add/<int:num1>/<int:num2>')
def add(num1 ,num2):
    return f'{num1} + {num2} = {num1 + num2}'


@app.route('/handel_url_param')
def handel_url():
    return str(request.args)

if __name__ == '__main__':

    # No need for debug to be true when deploying and running it should be False
    # keeping host='0.0.0.0' keeps the localhost and port automatically
    app.run(host='192.168.56.1' , port=8080, debug=True)