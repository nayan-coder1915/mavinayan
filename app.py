<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MY THAR 2027</title>
<style>
body{background:#000; color:white; text-align:center; font-family:Arial; overflow:hidden}
h1{color:red; font-size:32px; margin-top:20px}
#road{width:100%; height:180px; border-bottom:4px dashed yellow; position:relative; margin-top:40px; overflow:hidden}
#thar{font-size:110px; position:absolute; left:10px; top:20px; transition:1s;}
#door{font-size:40px; position:absolute; top:70px; left:180px; display:none;}
button{padding:15px 25px; font-size:20px; border:none; border-radius:15px; margin:10px; font-weight:bold}
#openBtn{background:#ffcc00}
#startBtn{background:red; color:white}
#light{font-size:30px; display:none}
</style>
</head>
<body>

<h1>🔥 2027 IS LOADING... BABY 🔥</h1>
<h2>Dream Bigger - Work Harder - Just Do And Die 💀</h2>

<div id="road">
  <div id="thar">🚙</div>
  <div id="door">🚪</div>
</div>

<div id="light">💡💡 HEADLIGHT ON - THAR READY 💡💡</div>
<h2 id="msg">Thar bandh che...</h2>

<br>
<button id="openBtn" onclick="kholo()">🚪 THAR KHOLO</button>
<button id="startBtn" onclick="chalavo()">🚙 THAR CHALAVO</button>

<script>
function kholo(){
  document.getElementById("door").style.display="block";
  document.getElementById("msg").innerHTML="Thar khuli gayi bhai! Besi ja! 😎🔥";
  document.getElementById("light").style.display="block";
}
function chalavo(){
  let t = document.getElementById("thar");
  let d = document.getElementById("door");
  d.style.display="none";
  t.style.left="80%";
  document.getElementById("msg").innerHTML="VRRROOOMMM... THAR NIKLI PADI! 🚙💨 2027 MA THAR PAKKI!";
  setTimeout(()=>{ t.style.left="10px"; }, 2000);
}
</script>

</body>
</html>
