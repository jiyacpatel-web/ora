from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Jiya's Portfolio</h1>

    <p>Welcome to my portfolio website.</p>

    <a href="/about">About Me</a>
    """

@app.route("/about")
def about():
    return """
    <h1>About Me</h1>

    <p>
    I am learning Flask and backend development.
    </p>

    <a href="/">Home</a>
    """

if __name__ == "__main__":
    app.run(debug=True, port=5003)