import sqlalchemy as sq
from sqlalchemy.orm import relationship

from model.book import Book
from model.shop import Shop
from repository.repository import Base


class Stock(Base):
    __tablename__ = "stock"

    id = sq.Column(sq.Integer, primary_key=True)
    count = sq.Column(sq.Integer, nullable=False)
    id_book = sq.Column(sq.Integer, sq.ForeignKey("book.id"), nullable=False)
    id_shop = sq.Column(sq.Integer, sq.ForeignKey("shop.id"), nullable=False)

    __table_args__ = (
        sq.CheckConstraint('count >= 0', name='check_count_non_negative'),
    )

    book = relationship(Book, backref="stock")
    shop = relationship(Shop, backref="stock")
