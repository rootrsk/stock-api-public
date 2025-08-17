
from flask import jsonify,request,g
import requests

def generate_fyers_access_token():
    try:
        auth_code = request.args.get("auth_code")
        user = g.user
        response = requests.request(
            url = "https://api-t1.fyers.in/api/v3/validate-authcode",
            method="post",
            json={
                "appIdHash": user.fyers_app_hash,
                "code": auth_code,
                "grant_type": "authorization_code"
            }
        )
        return jsonify({
            "status_code": 200,
            "message": "Token Generated Successfully",
            "data": response.json()
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })