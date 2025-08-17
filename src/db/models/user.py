from mongoengine import Document, StringField, IntField, connect, ValidationError
import bcrypt
import jwt 
import json
SECRET_KEY = os.getenv("STOCK_AUTH_SECRET_KEY")

class User(Document):
    username = StringField(required=True, unique=True)
    email = StringField(required=True, unique=True)
    password = StringField(required=True)
    fyers_app_id = StringField()
    fyers_app_secret = StringField()
    fyers_app_hash = StringField()

    def set_password(self, raw_password):
        self.password = bcrypt.hashpw(raw_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, raw_password):
        return bcrypt.checkpw(raw_password.encode('utf-8'), self.password.encode('utf-8'))

    def generate_auth_token(self):
        payload = {
			"username": self.username,
		}
        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        return token

    @classmethod
    def validate_auth_token(cls, token):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            return cls.objects(username=payload['username']).first()
        except jwt.ExpiredSignatureError:
            return False
        except jwt.InvalidTokenError:
            return False
	
    @classmethod
    def get_user(cls, username, password):
        """Class method to authenticate a user by username and password"""
        user = cls.objects(username=username).first()
        if user and user.check_password(password):
            return user
        return None

    @classmethod
    def save_user(cls, username,email,password):
        """Creates and saves a new user with hashed password"""
        if cls.objects(username=username).first():
            raise ValidationError("Username already exists")

        user = cls(username=username,email=email)
        user.set_password(password)
        user.save()
        return user

    @classmethod
    def update_user(cls, username, **kwargs):
        user = cls.objects(username=username).first()
        if not user:
            return None
        if 'password' in kwargs:
            raw_password = kwargs.pop('password')
            user.set_password(raw_password)
        
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        user.save()
        return user