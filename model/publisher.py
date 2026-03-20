import sqlalchemy as sq
from repository.repository import Base


class Publisher(Base):
    __tablename__ = "publisher"

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=25), unique=True)
