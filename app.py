
from flask import Flask, render_template, request

app = Flask(__name__)


class Barbie:

    def check_name(self, name):
        if name.strip().lower() == "archana":
            return "success", True

        else:
            return "This is not your name. Please try again.", False


barbie = Barbie()


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""
    success = False
    entered_name = ""

    if request.method == "POST":
        entered_name = request.form.get("name", "")

        message, success = barbie.check_name(entered_name)

    return render_template(
        "index.html",
        message=message,
        success=success,
        entered_name=entered_name
    )


if __name__ == "__main__":
    app.run(debug=True)
