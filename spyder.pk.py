import webbrowser
import os

name = "gagana"   # Change name here
photo = "C:/Users/DELL/Downloads/pic 1.jpeg"   # Your image file name

html_content = f"""
<!DOCTYPE html>
<html>
<head>
<title>Happy Birthday {name}!</title>
<style>
body {{
    margin: 0;
    padding: 0;
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
    background: linear-gradient(270deg, #ff9a9e, #fad0c4, #fad0c4);
    background-size: 600% 600%;
    animation: gradientBG 10s ease infinite;
    overflow: hidden;
}}

@keyframes gradientBG {{
    0% {{background-position: 0% 50%;}}
    50% {{background-position: 100% 50%;}}
    100% {{background-position: 0% 50%;}}
}}

h1 {{
    font-size: 55px;
    margin-top: 30px;
    color: white;
    text-shadow: 2px 2px 10px #ff0080;
    animation: glow 2s infinite alternate;
}}

@keyframes glow {{
    from {{text-shadow: 0 0 10px #fff;}}
    to {{text-shadow: 0 0 20px #ff00ff;}}
}}

img {{
    margin-top: 20px;
    border-radius: 15px;
    border: 6px solid white;
    box-shadow: 0 0 25px #ff00cc;
}}

.balloon {{
    position: absolute;
    bottom: -100px;
    width: 60px;
    height: 80px;
    background: red;
    border-radius: 50%;
    animation: float 10s infinite;
}}

@keyframes float {{
    0% {{transform: translateY(0);}}
    100% {{transform: translateY(-110vh);}}
}}

</style>
</head>

<body>

<h1>🎉 Happy Birthday {name}! 🎂</h1>

<img src="{photo}" alt="Birthday Photo">

<p style="color:white; font-size:25px;">
Wishing you happiness, success, and endless joy! 💖
</p>

<div class="balloon" style="left:10%; background:#ff4d4d;"></div>
<div class="balloon" style="left:30%; background:#4d79ff; animation-duration:8s;"></div>
<div class="balloon" style="left:50%; background:#33cc33; animation-duration:12s;"></div>
<div class="balloon" style="left:70%; background:#ffcc00; animation-duration:9s;"></div>
<div class="balloon" style="left:90%; background:#cc33ff; animation-duration:11s;"></div>

</body>
</html>
"""

file_path = "beautiful_birthday.html"

with open(file_path, "w", encoding="utf-8") as file:
    file.write(html_content)

webbrowser.open("file://" + os.path.realpath(file_path))