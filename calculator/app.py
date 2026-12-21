
from flask import Flask, render_template, request
from calculator import generate_calculator

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        operator = request.form.get("operator")
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))

        result = generate_calculator(operator, num1, num2)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
