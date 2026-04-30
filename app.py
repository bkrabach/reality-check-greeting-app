from flask import Flask, request, render_template_string

app = Flask(__name__)

INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Greeting App</title>
</head>
<body>
  <h1>Greeting App</h1>
  <p>Enter your name below to see a personalized greeting.</p>
  <form method="post" action="/greet" id="greet-form">
    <label for="name">Your name:</label>
    <input type="text" id="name" name="name" required>
    <button type="submit" id="submit-btn">Greet me</button>
  </form>
</body>
</html>
"""

GREET_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Greeting</title>
</head>
<body>
  <h1 id="greeting">Hello, {{ name }}!</h1>
  <p>Welcome to the greeting app.</p>
  <a href="/" id="back-link">Greet someone else</a>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def index():
    return INDEX_HTML


@app.route("/greet", methods=["POST"])
def greet():
    name = request.form.get("name", "").strip()
    if not name:
        name = "stranger"
    return render_template_string(GREET_HTML, name=name)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
