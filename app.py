from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>My Dockerized Web Application</h1>
    <p>Successfully deployed using Docker!</p>
    <p>Built by an AWS Cloud Engineer.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
