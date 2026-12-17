from flask import Flask, render_template

# Flask must be imported to access the Flask class and render_template()
# for loading HTML templates from the templates/ folder instead of writing raw HTML in Python.

# Create the Flask application object: it acts as the central WSGI app that holds
# configuration, routing rules, and static/template settings.
app = Flask(__name__)


# How a browser request works:
# 1. Browser sends an HTTP request for a URL (e.g., /about).
# 2. Flask matches the URL via @app.route() to the decorated view function.
# 3. The function runs and returns a response (rendered HTML) back to the browser.


# @app.route("/") registers "/" in Flask's URL map and binds it to home().
@app.route("/")
def home():
    # render_template() separates markup from Python logic and lets Jinja2 render HTML cleanly.
    return render_template("home.html")


# @app.route("/about") connects "/about" to about().
@app.route("/about")
def about():
    return render_template("about.html")


# @app.route("/contact") connects "/contact" to contact().
@app.route("/contact")
def contact():
    return render_template("contact.html")


# Run the Flask application
if __name__ == "__main__":
    app.run(debug=True)