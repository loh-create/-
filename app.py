from flask import Flask, render_template, request
from women import women

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", women=women)


@app.route("/booking/<int:id>")
def booking(id):

    woman = None

    for w in women:
        if w["id"] == id:
            woman = w
            break

    return render_template("booking.html", woman=woman)


@app.route("/success", methods=["POST"])
def success():

    phone = request.form["phone"]
    date = request.form["date"]
    time = request.form["time"]
    hours = request.form["hours"]

    return render_template(
        "success.html",
        phone=phone,
        date=date,
        time=time,
        hours=hours
    )


if __name__ == "__main__":
    app.run(debug=True)