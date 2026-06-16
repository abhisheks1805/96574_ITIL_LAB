from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to ITIL Exam"

@app.route("/modules")
def modules():
    return "PC, COSA, FCN, CF, NDC, CA, PKI, SC"

@app.route("/me")
def me():
    return "PRN - 260244223002 Name - Abhishek Phone - 9617645897"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000, debug=True)