from flask import Flask, request, jsonify
app = Flask(__name__)
medicines = []

@app.route("/")
def home():
    html = "<h2>Medicine Reminder & Expiry Alert</h2><h3>Add Medicine:</h3><form action='/api/medicines' method='post'>Name: <input name='name'><br>Time: <input name='time'><br>Expiry: <input name='expiry' type='date'><br><button>Add</button></form><h3>Medicines:</h3>"
    for m in medicines:
        html += f"<p>{m}</p>"
    return html

@app.route("/api/medicines", methods=["GET"])
def get_med():
    return jsonify(medicines)

@app.route("/api/medicines", methods=["POST"])
def add_med():
    name = request.form.get("name") or request.json.get("name")
    medicines.append(name)
    return "Medicine Added! <a href='/'>Go Back</a>"

@app.route("/api/login", methods=["POST"])
def login():
    d = request.json
    if d.get("username")=="admin" and d.get("password")=="1234":
        return jsonify({"message":"Login Success"})
    return jsonify({"message":"Login Failed"}), 401

if __name__ == "__main__":
    app.run()
