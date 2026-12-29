from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, CI/CD!"

@app.route("/health")
def health():
    return "OK"

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(
        app.static_folder,
        'favicon.ico'
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    