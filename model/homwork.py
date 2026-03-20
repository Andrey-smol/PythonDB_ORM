# import sqlalchemy as sq
# from sqlalchemy.orm import relationship
#
# from model.course import Course
# from repository.repository import Base
#
#
# class Homework(Base):
#     __tablename__ = "homework"
#
#     id = sq.Column(sq.Integer, primary_key=True)
#     number = sq.Column(sq.Integer, nullable=False)
#     description = sq.Column(sq.Text, nullable=False)
#     course_id = sq.Column(sq.Integer, sq.ForeignKey("course.id"), nullable=False)
#
#     # course = relationship(Course, back_populates="homework")
#     course = relationship(Course, backref="homework")
#
#     def __str__(self):
#         return f'homework: {self.id}, {self.number=}, {self.description=}, {self.course_id=}'