from flask import Flask, request, jsonify, render_template
from engine import simulate

app = Flask(__name__, static_folder="static", template_folder="templates")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run():
    code = request.json["code"]
    return jsonify(simulate(code))

if __name__ == "__main__":
    app.run(debug=True)
