import logging
from datetime import date
from flask_sqlalchemy import SQLAlchemy

logger = logging.getLogger("flask.app")
db = SQLAlchemy()


def init_db(app):
    """Initialize the SQLAlchemy app"""
    Account.init_db(app)


class DataValidationError(Exception):
    """Used for data validation errors when deserializing"""


class Account(db.Model):
    """Class that represents an Account"""
    __tablename__ = 'accounts'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64))
    email = db.Column(db.String(64))
    address = db.Column(db.String(256))
    phone_number = db.Column(db.String(32), nullable=True)
    date_joined = db.Column(
        db.Date(), nullable=False, default=date.today()
    )

    def __repr__(self):
        return f"<Account {self.name} id=[{self.id}]>"

    def create(self):
        logger.info("Creating %s", self.name)
        self.id = None
        db.session.add(self)
        db.session.commit()

    def update(self):
        logger.info("Saving %s", self.name)
        if not self.id:
            raise DataValidationError(
                "Update called with empty ID field"
            )
        db.session.commit()

    def delete(self):
        logger.info("Deleting %s", self.name)
        db.session.delete(self)
        db.session.commit()

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "address": self.address,
            "phone_number": self.phone_number,
            "date_joined": str(self.date_joined),
        }

    def deserialize(self, data):
        try:
            self.name = data["name"]
            self.email = data["email"]
            self.address = data["address"]
            self.phone_number = data.get("phone_number")
            if "date_joined" in data:
                self.date_joined = date.fromisoformat(
                    data["date_joined"]
                )
        except KeyError as error:
            raise DataValidationError(
                "Invalid Account: missing " + error.args[0]
            ) from error
        return self

    @classmethod
    def init_db(cls, app):
        logger.info("Initializing database")
        db.init_app(app)
        with app.app_context():
            db.create_all()

    @classmethod
    def all(cls):
        logger.info("Processing all Accounts")
        return cls.query.all()

    @classmethod
    def find(cls, account_id):
        logger.info("Processing lookup for id %s ...", account_id)
        return cls.query.get(account_id)

    @classmethod
    def find_by_name(cls, name):
        logger.info("Processing name query for %s ...", name)
        return cls.query.filter(cls.name == name)