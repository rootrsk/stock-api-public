from src.db.models.stock import Stock
from flask import jsonify,request,g

def get_stock():
    pass

def create_stock():
    name= request.json.get('name')
    symbol= request.json.get('symbol')
    Stock.create_stock(name=name,symbol=symbol)

def update_stock():
    pass

def delete_stock():
    pass