from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Namaste Vadodara! Hu coder chu</h1>"

app.run(debug=True)