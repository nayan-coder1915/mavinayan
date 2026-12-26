from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1 style='text-align:center'>Namaste Nitudi!<br>I AM NAYAN</h1><h2 style='text-align:center'>ME TUMKO BAHOT MISS KARATA HU🔥</h2><div style='text-align:center'><button onclick=\"alert('Kem cho Vadodara!')\" style='background:#ff2d55;color:white;padding:15px 30px;font-size:20px;border:none;border-radius:30px'>Mane Click Karo 👈</button></div>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
