from mongoengine import ValidationError,connect
import os
def connect_to_mongodb():
    try:
        db = connect(
            host = os.getenv("STOCK_MONGO_DB"),
            db="stockers"
        )
        print("Connection Successful")
    except Exception as e:
        print("Connection Failed:", e)