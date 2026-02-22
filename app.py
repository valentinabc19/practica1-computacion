from flask import Flask, render_template, jsonify
import socket
import os

app = Flask(__name__)

TOP_SONGS = [
    {
        "position": 1,
        "title": "Blinding Lights",
        "artist": "The Weeknd",
        "album": "After Hours",
        "streams": "4.0B",
        "duration": "3:20",
        "genre": "Synthpop",
        "cover": "https://i.scdn.co/image/ab67616d0000b273ef017e899c0547b8e681f4ec",
        "color": "#1DB954"
    },
    {
        "position": 2,
        "title": "Shape of You",
        "artist": "Ed Sheeran",
        "album": "Divide",
        "streams": "3.6B",
        "duration": "3:53",
        "genre": "Pop",
        "cover": "https://i.scdn.co/image/ab67616d0000b2734281703ef17c4d41e5fdbf5d",
        "color": "#E8115B"
    },
    {
        "position": 3,
        "title": "Someone Like You",
        "artist": "Adele",
        "album": "21",
        "streams": "2.9B",
        "duration": "4:45",
        "genre": "Soul",
        "cover": "https://i.scdn.co/image/ab67616d0000b2732118bf9b198b05a95ded6300",
        "color": "#509BF5"
    },
    {
        "position": 4,
        "title": "Dance Monkey",
        "artist": "Tones and I",
        "album": "The Kids Are Coming",
        "streams": "2.8B",
        "duration": "3:29",
        "genre": "Electropop",
        "cover": "https://i.scdn.co/image/ab67616d0000b27387842bcc6f85b9fe72f4d975",
        "color": "#F59B23"
    },
    {
        "position": 5,
        "title": "Sunflower",
        "artist": "Post Malone",
        "album": "Spider-Man: Into the Spider-Verse",
        "streams": "3.1B",
        "duration": "2:38",
        "genre": "Hip-Hop",
        "cover": "https://i.scdn.co/image/ab67616d0000b273f0e8c2753f60e87e49e69b73",
        "color": "#C2185B"
    },
    {
        "position": 6,
        "title": "Levitating",
        "artist": "Dua Lipa",
        "album": "Future Nostalgia",
        "streams": "2.5B",
        "duration": "3:23",
        "genre": "Disco-Pop",
        "cover": "https://i.scdn.co/image/ab67616d0000b2734bc66095f8a70bc4e6593f4f",
        "color": "#7C4DFF"
    },
    {
        "position": 7,
        "title": "Stay",
        "artist": "The Kid LAROI & Justin Bieber",
        "album": "F*CK LOVE 3",
        "streams": "2.4B",
        "duration": "2:21",
        "genre": "Pop",
        "cover": "https://i.scdn.co/image/ab67616d0000b2737e8dfe536e29e5b6f7d56e1f",
        "color": "#00BCD4"
    },
    {
        "position": 8,
        "title": "Bad Guy",
        "artist": "Billie Eilish",
        "album": "When We All Fall Asleep",
        "streams": "2.3B",
        "duration": "3:14",
        "genre": "Electropop",
        "cover": "https://i.scdn.co/image/ab67616d0000b273b0e4da41a3901d0c2f9bf7f0",
        "color": "#CDDC39"
    },
    {
        "position": 9,
        "title": "Dynamite",
        "artist": "BTS",
        "album": "Dynamite",
        "streams": "1.8B",
        "duration": "3:19",
        "genre": "K-Pop",
        "cover": "https://i.scdn.co/image/ab67616d0000b27394b4c4acf2e5c99e7b3dc73b",
        "color": "#FF6B6B"
    },
    {
        "position": 10,
        "title": "Watermelon Sugar",
        "artist": "Harry Styles",
        "album": "Fine Line",
        "streams": "2.0B",
        "duration": "2:54",
        "genre": "Pop-Rock",
        "cover": "https://i.scdn.co/image/ab67616d0000b273daab5785c7f4a3cd64bfa813",
        "color": "#FF9800"
    }
]

# ─────────────────────────────────────────────
# Ruta raíz — muestra el top musical
# ─────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html', songs=TOP_SONGS)

# ─────────────────────────────────────────────
# Ruta /health — estado del servidor
# ─────────────────────────────────────────────
@app.route('/health')
def health():
    return jsonify({
        "status": "OK",
        "message": "Servidor funcionando correctamente",
        "service": "Spotify Top Music App"
    }), 200

# ─────────────────────────────────────────────
# Ruta /info — IP y hostname del servidor
# ─────────────────────────────────────────────
@app.route('/info')
def info():
    hostname = socket.gethostname()
    try:
        ip = socket.gethostbyname(hostname)
    except:
        ip = "No disponible"
    return render_template('info.html', hostname=hostname, ip=ip)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
