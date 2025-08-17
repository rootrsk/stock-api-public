from src.db.models.stock import Stock
from flask import jsonify,request,g

def add_new_stock():
    try:
        stocks = request.json.get('stocks')
        messages = []
        for stock in stocks:
            name = stock.get("name")
            symbol = stock.get("symbol")
            try:
                Stock.create_stock(name=name,symbol=symbol)
                messages.append(f"{symbol} added Successfully.")
            except Exception as e:
                messages.append(f"{symbol} Failed to Add.")
        return jsonify({
            "message": "/n".join(messages),
            "status_code": 200
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })

def delete_stock():
    try:
        symbol = request.json.get('symbol')
        info = Stock.delete_stock(symbol)
        return jsonify({
            **info,
            "status_code": 200
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })

def update_stock():
    try: 
        symbol = request.json.get('symbol')
        name = request.json.get('name')
        info = Stock.update_stock(symbol=symbol,name=name)
        return jsonify({
            **info,
            "status_code": 200
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })    

def get_stocks():
    try:
        stocks = Stock.get_all_stocks()
        return jsonify({
            "data": stocks,
            "status_code": 200,
        })
    except Exception as e:
        return jsonify({
            "error":str(e),
            "status_code": 500,
        })
