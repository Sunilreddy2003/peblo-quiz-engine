from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Table 1: Source PDFs
class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True)
    file_name = Column(String)
    grade = Column(Integer)
    subject = Column(String)


# Table 2: Text Chunks
class Chunk(Base):
    __tablename__ = "chunks"

    id = Column(Integer, primary_key=True)
    source_id = Column(Integer, ForeignKey("sources.id"))
    text = Column(String)


# Table 3: Quiz Questions
class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True)
    chunk_id = Column(Integer)
    question = Column(String)
    type = Column(String)
    options = Column(String)
    answer = Column(String)
    difficulty = Column(String)


# Table 4: Student Answers
class StudentAnswer(Base):
    __tablename__ = "student_answers"

    id = Column(Integer, primary_key=True)
    student_id = Column(String)
    question_id = Column(Integer)
    selected_answer = Column(String)