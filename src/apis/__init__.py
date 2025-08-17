from flask import Flask
from .stock import add_new_stock,get_stocks,update_stock,delete_stock
from .user_auth import login_user,user_info,update_user_profile
from .broker import generate_fyers_access_token
def add_routes(app:Flask):
    #Stock
    app.add_url_rule("/api/stock/add-new-stock",view_func=add_new_stock,methods=["POST"])
    app.add_url_rule("/api/stock/get-stocks",view_func=get_stocks,methods=["GET"])
    app.add_url_rule("/api/stock/update-stocks",view_func=update_stock,methods=["PUT"])
    app.add_url_rule("/api/stock/delete-stocks",view_func=delete_stock,methods=["DELETE"])

    #User
    app.add_url_rule("/api/user/login",view_func=login_user,methods=["POST"])
    app.add_url_rule("/api/user/me",view_func=user_info,methods=["GET","POST"])
    app.add_url_rule("/api/user/update-profile",view_func=update_user_profile,methods=["PUT"])

    #Broker 
    app.add_url_rule("/api/broker/generate-fyers-access-token",view_func=generate_fyers_access_token,methods=["POST","GET"])




    