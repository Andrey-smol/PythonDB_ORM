from datetime import datetime

import sqlalchemy as sq
from sqlalchemy.orm import relationship, validates
from model.stock import Stock
from repository.repository import Base


class Sale(Base):
    __tablename__ = "sale"

    id = sq.Column(sq.Integer, primary_key=True)
    price = sq.Column(sq.Integer, nullable=False)
    date_sale = sq.Column(sq.Date, nullable=False)
    id_stock = sq.Column(sq.Integer, sq.ForeignKey("stock.id"), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)

    stock = relationship(Stock, backref="sale")

    __table_args__ = (
        sq.CheckConstraint('count >= 0', name='sale_check_non_negative'),
        sq.CheckConstraint('price > 0', name='sale_check_positive')
    )

    @validates('date_sale')
    def validate_date_sale(self, key, value):
        try:
            datetime.strptime(value, '%d-%m-%Y')
            # Преобразуем строку в объект datetime

            date_value = datetime.strptime(value, '%d-%m-%Y')
        except ValueError:
            raise ValueError("Date must be in the format DD-MM-YYYY")

        if date_value > datetime.now():
            raise ValueError("Date of sale cannot be in the future")

        return value
