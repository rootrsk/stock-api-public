import os
from flask import Flask,request, jsonify, g
from src.sockets.socket import socketio_server, app
from src.db.connection.connect import connect_to_mongodb
from src.apis import add_routes
from src.db.models.user import User

@app.before_request
def check_token():
    unprotected_routes = [
        "/api/user/login",
    ]
    print("endpont: ",request.endpoint)
    if request.path in set(unprotected_routes):
        return
    token = None
    auth_header = request.headers.get('Authorization')
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]

    if not token:
        return jsonify({
            "error": "Token missing",
            "status_code": 400,
        })
    user = User.validate_auth_token(token)
    if not user:
        return jsonify({
            "error": "Invalid or expired token",
            "status_code": 400
        })
    g.user = user
    g.token = token

connect_to_mongodb()
add_routes(app)


@app.route('/')
def hello_world():
    return 'Hello, Cloud Run from Python!'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    socketio_server.run(app, host='0.0.0.0', port=port,debug=True,allow_unsafe_werkzeug=True)