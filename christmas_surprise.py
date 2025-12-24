import webbrowser

friend_name = "S💖"
your_name = "Koustav"

html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>A Special Christmas 🎄</title>

<style>
body {{
    margin: 0;
    height: 100vh;
    background: linear-gradient(120deg, #b30000, #006400);
    font-family: 'Segoe UI', sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
    color: white;
    overflow: hidden;
}}

.card {{
    background: rgba(255,255,255,0.18);
    backdrop-filter: blur(14px);
    border-radius: 30px;
    padding: 35px;
    width: 90%;
    max-width: 520px;
    text-align: center;
    box-shadow: 0 0 60px rgba(0,0,0,0.6);
    animation: float 4s ease-in-out infinite;
}}

@keyframes float {{
    0% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-15px); }}
    100% {{ transform: translateY(0); }}
}}

.photo {{
    width: 150px;
    height: 150px;
    border-radius: 50%;
    border: 4px solid gold;
    object-fit: cover;
    margin: 15px auto;
}}

#message {{
    font-size: 1.15em;
    line-height: 1.6;
    min-height: 170px;
}}

button {{
    margin-top: 20px;
    padding: 14px 32px;
    border: none;
    border-radius: 40px;
    background: gold;
    font-size: 1.05em;
    cursor: pointer;
    transition: 0.3s;
}}

button:hover {{
    background: white;
    transform: scale(1.05);
}}

.snow {{
    position: fixed;
    top: -10px;
    animation: fall linear infinite;
}}

@keyframes fall {{
    to {{ transform: translateY(110vh); }}
}}

.firework {{
    position: fixed;
    font-size: 28px;
    animation: boom 1.5s ease-out;
}}

@keyframes boom {{
    0% {{ transform: scale(0); opacity: 1; }}
    100% {{ transform: scale(2); opacity: 0; }}
}}
</style>
</head>

<body>

<div class="card">
    <h1>🎄 Merry Christmas 🎄</h1>
    <h2>Dear {friend_name}</h2>

    <img src="friend.jpg" class="photo">

    <div id="message"></div>

    <button onclick="surprise()">Open Your Surprise 🎁</button>

    <h3>💝 — From {your_name}</h3>
</div>

<!-- ✅ CORRECT AUDIO -->
<audio id="bgMusic" loop>
    <source src="omaahi.mp3" type="audio/mpeg">
</audio>

<script>
// Typing Effect
let text = `You are truly one of a kind ✨

Your kindness, smile, and presence
make the world brighter 🌟

This Christmas,
I just want you to know
how special you are 💖

May happiness follow you,
success find you,
and joy stay with you always 🎄`;

let i = 0;
function typeEffect() {{
    if (i < text.length) {{
        document.getElementById("message").innerHTML += text.charAt(i);
        i++;
        setTimeout(typeEffect, 35);
    }}
}}
typeEffect();

// Snow
for (let i = 0; i < 70; i++) {{
    let s = document.createElement("div");
    s.className = "snow";
    s.innerHTML = "❄";
    s.style.left = Math.random() * 100 + "vw";
    s.style.fontSize = Math.random() * 20 + 10 + "px";
    s.style.animationDuration = Math.random() * 6 + 5 + "s";
    document.body.appendChild(s);
}}

// Fireworks
function fireworks() {{
    let f = document.createElement("div");
    f.className = "firework";
    f.innerHTML = "🎆";
    f.style.left = Math.random() * 100 + "vw";
    f.style.top = Math.random() * 100 + "vh";
    document.body.appendChild(f);
    setTimeout(() => f.remove(), 1500);
}}

// Surprise Button
function surprise() {{
    const music = document.getElementById("bgMusic");
    music.volume = 0.7;
    music.play();   // ✅ Audio plays here

    alert("You mean more than words can say 💖🎄");

    setInterval(fireworks, 700);
}}
</script>

</body>
</html>
"""

with open("christmas_surprise.html", "w", encoding="utf-8") as f:
    f.write(html)

webbrowser.open("christmas_surprise.html")
