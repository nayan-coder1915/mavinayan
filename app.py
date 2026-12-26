from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head><title>Nitudi</title>
    <style>
    body { text-align: center; background: black; color: white; font-family: Arial; padding-top: 30px; }
    button { background: red; color: white; font-size: 22px; padding: 15px 30px; border: none; border-radius: 20px; }
    #photo { display: none; margin-top: 20px; }
    img { width: 320px; border-radius: 20px; }
    </style>
    </head>
    <body>
    <h1>Namaste Nitudi!</h1>
    <h2>I AM NAYAN</h2>
    <h3>ME TUMKO BAHOT MISS KARATA HU</h3>
    <p>Gusso na kar Nitudi, Sorry 🥺❤️</p>
    <button onclick="showPhoto()">Mane Click Karo</button>
    <div id="photo">
    <img src="https://i.postimg.cc/8cX2Qv0j/sorry-nitudi.jpg">
    <p>Jo, aa hu chu! 😍</p>
    </div>
    <script>
    function showPhoto() {
      document.getElementById("photo").style.display = "block";
    }
    </script>
    </body>
    </html>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
