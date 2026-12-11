
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/research")
def research():
    return render_template("research.html")

@app.route("/india-data")
def india_data():
    return render_template("india_data.html")

@app.route("/methodology")
def methodology():
    return render_template("methodology.html")

@app.route("/prototype")
def prototype():
    return render_template("prototype.html")

@app.route("/findings")
def findings():
    return render_template("findings.html")


if __name__ == "__main__":
    app.run(debug=True)

