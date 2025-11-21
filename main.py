import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE_TEMPLATE = """
<!doctype html>
<html>
  <head>
    <title>Simple Google Cloud Python App</title>
    <meta charset="utf-8">
  </head>
  <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 40px auto;">
    <h1>Simple Python App on Google Cloud</h1>
    <p>Type your name and a message, and I’ll answer back ✨</p>

    <form method="POST" action="/">
      <label>Your name:</label><br>
      <input type="text" name="name" placeholder="Akop" required><br><br>

      <label>Your message:</label><br>
      <input type="text" name="message" placeholder="Say something!" required style="width: 100%;"><br><br>

      <button type="submit">Send</button>
    </form>

    {% if reply %}
      <hr>
      <h2>Reply</h2>
      <p>{{ reply }}</p>
    {% endif %}
  </body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    reply = None

    if request.method == "POST":
        name = request.form.get("name", "Friend")
        message = request.form.get("message", "").strip()

        if message:
            reply = f"Hi {name}! You said: '{message}'. Thanks for trying the app on Google Cloud 🚀"
        else:
            reply = f"Hi {name}! You didn’t type a message."

    return render_template_string(PAGE_TEMPLATE, reply=reply)


if __name__ == "__main__":
    # Cloud Run will set the PORT environment variable
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
