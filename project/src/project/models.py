from sqlalchemy import Integer, String, ForeignKey, Text, Date, create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column, relationship
from datetime import date
from dotenv import load_dotenv
import os

load_dotenv()

postgres_db = os.getenv('POSTGRES_URL')

engine = create_engine(postgres_db, echo=False)
DBSession = sessionmaker(bind=engine)
session = DBSession()


#Створення таблиць для груп, викладачів, предметів, студентів та оцінок

class Base(DeclarativeBase):
    pass

class Group(Base):
    __tablename__ = 'groups'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    
class Teacher(Base):
    __tablename__ = 'teachers'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(Text, nullable=False)
    
class Subject(Base):
    __tablename__ = 'subjects'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    teacher_id: Mapped[int] = mapped_column(ForeignKey('teachers.id'))
    teacher: Mapped['Teacher'] = relationship('Teacher')
    
class Student(Base):
    __tablename__ = 'students'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(Text, nullable=False)
    group_id: Mapped[int] = mapped_column(ForeignKey('groups.id'))
    group: Mapped['Group'] = relationship('Group')
    
class Grade(Base):
    __tablename__ = 'grades'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    grade: Mapped[int] = mapped_column(Integer, nullable=False)
    student_id: Mapped[int] = mapped_column(ForeignKey('students.id'))
    subject_id: Mapped[int] = mapped_column(ForeignKey('subjects.id'))
    date_received: Mapped[date] = mapped_column(Date, nullable=False)
    student: Mapped['Student'] = relationship('Student')
    subject: Mapped['Subject'] = relationship('Subject')
    
    
if __name__ == '__main__':
    Base.metadata.create_all(engine)
    print('Tables created')
    