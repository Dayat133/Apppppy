from flask import Flask, render_template_string, request, send_file, redirect
import requests
import os
from pytube import YouTube

app = Flask(__name__)

# Unsplash API
UNSPLASH_API = "fI3XugO1iSDSN-UFw0ZLEqG6wwNtclFh1XZ2_gz1TSs"
LOGO_URL = "https://files.catbox.moe/u2dezp.jpeg"

# HTML Template
HTML = """
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Yatzx Tools</title>
<style>
  body {
    margin: 0;
    font-family: 'Share Tech Mono', monospace;
    background: linear-gradient(270deg, #0ff, #f0f, #0ff);
    background-size: 600% 600%;
    animation: gradient 10s ease infinite;
    color: white;
    text-align: center;
  }
  @keyframes gradient {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
  }
  .container {
    padding: 30px;
  }
  img.logo {
    width: 130px;
    border-radius: 50%;
    box-shadow: 0 0 25px #0ff;
  }
  h1 {
    font-size: 2.5em;
    text-shadow: 0 0 20px #0ff;
    margin-bottom: 20px;
  }
  form {
    margin: 20px 0;
  }
  input[type=text] {
    padding: 10px;
    width: 60%;
    border: none;
    border-radius: 10px;
    text-align: center;
    outline: none;
  }
  button {
    margin-top: 10px;
    padding: 10px 25px;
    background: none;
    border: 2px solid #0ff;
    color: white;
    border-radius: 15px;
    cursor: pointer;
    transition: 0.3s;
  }
  button:hover {
    background: #0ff;
    color: #000;
    box-shadow: 0 0 15px #0ff;
    transform: scale(1.1);
  }
  .result img {
    width: 300px;
    border-radius: 20px;
    margin-top: 20px;
    box-shadow: 0 0 15px #0ff;
  }
</style>
</head>
<body>
<div class="container">
  <img src="{{ logo }}" class="logo"><br>
  <h1>⚡ Yatzx Tools ⚡</h1>

  <form action="/get_html" method="post">
    <input type="text" name="url" placeholder="Masukkan URL HTML..." required>
    <button type="submit">Ambil File HTML</button>
  </form>

  <form action="/youtube" method="post">
    <input type="text" name="yt_url" placeholder="Masukkan Link YouTube..." required>
    <button type="submit">Download Video</button>
  </form>

  <form action="/unsplash" method="post">
    <input type="text" name="query" placeholder="Cari foto di Indonesia..." required>
    <button type="submit">Cari Foto</button>
  </form>

  <form action="/chibi">
    <button type="submit">Buat Foto Chibi Gratis 🎨</button>
  </form>

  {% if photo_url %}
    <div class="result">
      <h3>Foto Ditemukan:</h3>
      <img src="{{ photo_url }}">
    </div>
  {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML, logo=LOGO_URL)

@app.route("/get_html", methods=["POST"])
def get_html():
    url = request.form["url"]
    try:
        r = requests.get(url)
        file_path = "downloaded_page.html"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(r.text)
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        return f"<h3 style='color:red;'>Gagal ambil HTML: {e}</h3>"

@app.route("/youtube", methods=["POST"])
def youtube():
    yt_url = request.form["yt_url"]
    try:
        yt = YouTube(yt_url)
        stream = yt.streams.get_highest_resolution()
        filename = yt.title + ".mp4"
        stream.download(filename=filename)
        return send_file(filename, as_attachment=True)
    except Exception as e:
        return f"<h3 style='color:red;'>Gagal download video: {e}</h3>"

@app.route("/unsplash", methods=["POST"])
def unsplash():
    query = request.form["query"]
    try:
        response = requests.get(
            f"https://api.unsplash.com/search/photos?query={query}&client_id={UNSPLASH_API}"
        ).json()
        photo_url = response["results"][0]["urls"]["regular"]
        return render_template_string(HTML, logo=LOGO_URL, photo_url=photo_url)
    except:
        return "<h3 style='color:red;'>Foto tidak ditemukan.</h3>"

@app.route("/chibi")
def chibi():
    return redirect("https://chibify.art/")  # Situs generator chibi gratis

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
