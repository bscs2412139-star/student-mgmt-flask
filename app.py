from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
students = []


@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    if query:
        filtered = [
            s for s in students
            if query in s["name"].lower() or query in s["roll"].lower()
        ]
    else:
        filtered = students
    return render_template("index.html", students=filtered, query=query)


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        roll = request.form.get("roll", "").strip()
        name = request.form.get("name", "").strip()
        dept = request.form.get("dept", "").strip()
        if roll and name:
            students.append({"roll": roll, "name": name, "dept": dept})
        return redirect(url_for("index"))
    return render_template("add_student.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
