from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head><meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
    body{background:black;color:white;text-align:center;font-family:Arial}
    h1{color:#ffcc00}
    #thar{font-size:110px;transition:1s;position:relative;left:0}
    button{padding:15px 25px;font-size:20px;border-radius:15px;border:none;margin:10px;font-weight:bold}
    </style></head>
    <body>
    <h1>🔥 THAR IS LOADING... BABY 🔥</h1>
    <h2>Dream Bigger... Work Harder...<br>JUST DO AND DIE 💀</h2>
    <h2>2027 MA THAR LAI NE J RAHISU! 🚙</h2>
    <div id="thar">🚙</div>
    <h2 id="msg">Thar bandh che...</h2>
    <button onclick="document.getElementById('msg').innerHTML='Thar khuli gayi! Besi ja 😎';document.getElementById('thar').style.left='70%'" style="background:#ffcc00">🚪 THAR KHOLO</button>
    <button onclick="document.getElementById('thar').style.left='0px';document.getElementById('msg').innerHTML='VRRROOMM... THAR NIKLI PADI!'" style="background:red;color:white">🚙 THAR CHALAVO</button>
    </body></html>
    """

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
