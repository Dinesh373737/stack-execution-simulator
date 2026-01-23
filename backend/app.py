from flask import Flask, request, jsonify, render_template
from engine import simulate
from expression_evaluator import evaluate_postfix, evaluate_prefix

app = Flask(__name__, static_folder="static", template_folder="templates")

@app.route("/")
def home():
    return render_template("menu.html")

@app.route("/function")
def function_mode():
    return render_template("function.html")

@app.route("/nested")
def nested_mode():
    return render_template("nested.html")

@app.route("/postfix")
def postfix_mode():
    return render_template("postfix.html")

@app.route("/prefix")
def prefix_mode():
    return render_template("prefix.html")

@app.route("/run", methods=["POST"])
def run():
    code = request.json["code"]
    return jsonify(simulate(code))

@app.route("/evaluate_postfix", methods=["POST"])
def eval_postfix():
    expression = request.json["expression"]
    return jsonify(evaluate_postfix(expression))

@app.route("/evaluate_prefix", methods=["POST"])
def eval_prefix():
    expression = request.json["expression"]
    return jsonify(evaluate_prefix(expression))

if __name__ == "__main__":
    app.run(debug=True)
