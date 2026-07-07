from flask import Flask
from flask_socketio import SocketIO

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

clients = []

@socketio.on("connect")
def connect():
    print("client connected")

@socketio.on("gif")
def send_gif(data):
    socketio.emit("show_gif", data)

@app.route("/")
def home():
    return "GIF server online"

socketio.run(app, host="0.0.0.0", port=10000)