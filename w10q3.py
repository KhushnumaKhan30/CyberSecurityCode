from flask import Flask, request, render_template_string

app = Flask(__name__)

# Dummy credentials
USERNAME = "admin"
PASSWORD = "admin123"

login_page = """
<form method="POST">
    Username: <input name="username"><br>
    Password: <input name="password" type="password"><br>
    <input type="submit" value="Login">
</form>
<p>{{ message }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            message = "Login Successful!"
        else:
            message = "Invalid Credentials"

    return render_template_string(login_page, message=message)

if __name__ == "__main__":
    app.run(debug=True)