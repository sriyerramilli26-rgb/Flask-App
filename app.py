from flask import Flask

app = Flask(__name__)

employees = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Mary"}
]

@app.route("/")
def home():
    return "Employee Directory Running"

@app.route("/employees")
def get_employees():
    return employees

@app.route("/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)