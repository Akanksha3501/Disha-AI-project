from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Agent Assist Running"

@app.route("/customer")
def customer():
    return render_template("customer.html")

@app.route("/assistant")
def assistant():
    return render_template("assistant.html")

if __name__ == "__main__":
    app.run(debug=True)
