import json
from mongoengine import Document, StringField, connect, DoesNotExist

class Stock(Document):
    name = StringField(required=True, unique=True)
    symbol = StringField(required=True, unique=True)

    @classmethod
    def create_stock(cls, symbol: str, name: str):
        stock = cls(symbol=symbol, name=name)
        stock.save()
        return json.loads(stock.to_json())

    @classmethod
    def get_all_stocks(cls):
        return json.loads(cls.objects().to_json())

    @classmethod
    def update_stock(cls, symbol: str, name: str):
        """
        Update the stock's name by its symbol.
        """
        try:
            stock = cls.objects.get(symbol=symbol)
            stock.name = name
            stock.save()
            return {
                "message": f"Stock {symbol} updated successfully", 
                "stock": json.loads(stock.to_json())
            }
        except DoesNotExist:
            return {"error": f"Stock with symbol '{symbol}' not found"}

    @classmethod
    def delete_stock(cls, symbol: str):
        """
        Delete the stock by its symbol.
        """
        try:
            stock = cls.objects.get(symbol=symbol)
            stock.delete()
            return {"message": f"Stock {symbol} deleted successfully"}
        except DoesNotExist:
            return {"error": f"Stock with symbol '{symbol}' not found"}
