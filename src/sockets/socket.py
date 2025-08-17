import socketio
import threading
from flask_cors import CORS
from flask import Flask,request,jsonify,g
from flask_socketio import SocketIO, emit,join_room,leave_room


app = Flask(__name__)
CORS(app)

socketio_client = socketio.Client()
socketio_server = SocketIO(app, cors_allowed_origins="*",async_mode="threading")