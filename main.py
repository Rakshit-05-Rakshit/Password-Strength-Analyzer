
from flask import Flask, render_template, request
from password_checker import analyze_password, generate_secure_password

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    generated_password = None

    if request.method == "POST":

        action = request.form.get("action")

        if action == "analyze":
            password = request.form.get("password", "")

            if password:
                result = analyze_password(password)
            else:
                result = "empty"

        elif action == "generate":
            generated_password = generate_secure_password()

    return render_template(
        "index.html",
        result=result,
        generated_password=generated_password
    )


if __name__ == "__main__":
    app.run(debug=False)
