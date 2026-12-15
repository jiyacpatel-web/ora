# Import Flask from the flask package.
# Flask is the framework that helps us create websites with Python.
from flask import Flask

# Create the Flask application.
# __name__ tells Flask where this file is located.
app = Flask(__name__)


# Route = URL path.
# "/" means the homepage.
# When someone visits http://127.0.0.1:5001/,
# Flask runs the function below.
@app.route("/")
def home():

    # return sends content back to the browser.
    # Triple quotes allow us to return multiple lines of HTML.
    return """
    <h1>Welcome Jiya!</h1>
    <p>My first Flask website is working 🚀</p>

    <!-- Clicking this link takes the user to /about -->
    <a href="/about">About Me</a>
    """


# This route handles the About page.
# When a user visits http://127.0.0.1:5001/about,
# Flask runs the function below.
@app.route("/about")
def about():

    # This HTML will be displayed on the About page.
    return """
    <h1>About Me</h1>
    <p>I am learning Python and Flask.</p>

    <!-- Clicking this link takes the user back home -->
    <a href="/">Home</a>
    """


# This checks if this file is being run directly.
# If yes, start the Flask web server.
if __name__ == "__main__":

    # debug=True:
    # - Automatically reloads when you save changes.
    # - Shows detailed error messages.
    #
    # port=5001:
    # - Runs the website on port 5001.
    # - Website URL becomes:
    #   http://127.0.0.1:5001
    app.run(debug=True, port=5001)