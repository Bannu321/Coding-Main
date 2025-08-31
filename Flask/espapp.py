from flask import Flask , send_from_directory, render_template


app = Flask(__name__, static_folder='static', template_folder='templates')

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('web', filename)

if __name__ == '__main__':
    app.run(host="192.168.1.4", port=8081, debug=True)
