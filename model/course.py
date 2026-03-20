# import sqlalchemy as sq
# from repository.repository import Base
#
#
# class Course(Base):
#     __tablename__ = "course"
#
#     id = sq.Column(sq.Integer, primary_key=True)
#     name = sq.Column(sq.String(length=40), unique=True)
#
#     # homework = relationship("Homework", back_populates="course")
#
#     def __str__(self):
#         return f'course: {self.id}, name: {self.name}'