
from flask import jsonify,request,g
from src.db.models.user import User

def login_user():
    try:
        username = request.json.get('username')
        password = request.json.get('password')

        if not username or not password:
            return jsonify({
                "error": "Username and password are required",
                "status_code": 400
            })
        user = User.get_user(username,password)
        token = user.generate_auth_token()

        return jsonify({
            "message": "Login successful",
            "token": token,
            "user": {
                "email": user.email,
                "username": user.username,
                "fyers_app_id": user.fyers_app_id,
                "fyers_app_secret": user.fyers_app_secret,
                "fyers_app_hash": user.fyers_app_hash
            },
            "status_code": 200
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })

def user_info():
    try:
        user = g.user
        token = g.token
        print("token",token)
        print("user",user)
        return jsonify({
            "message": "Login successful",
            "token": token,
            "user": {
                "email": user.email,
                "username": user.username,
                "fyers_app_id": user.fyers_app_id,
                "fyers_app_secret": user.fyers_app_secret,
                "fyers_app_hash": user.fyers_app_hash
            },
            "status_code": 200
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })

def update_user_profile():
    try:
        user = g.user
        token = g.token
        data = request.json
        print("Username: ",user.username)
        updated_user = User.update_user(username=user.username, **data)
        return jsonify({
            "message": "Profile updated successfully",
            "status_code": 200,
            "token": token,
            "user": {
                "username": updated_user.username,
                "email": updated_user.email,
                "fyers_app_id": updated_user.fyers_app_id,
                "fyers_app_secret": updated_user.fyers_app_secret,
                "fyers_app_hash": updated_user.fyers_app_hash
            }
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })


    