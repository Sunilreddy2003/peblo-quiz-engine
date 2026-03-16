from fastapi import FastAPI
from database import SessionLocal
from models import Question, StudentAnswer

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Peblo Quiz Engine Running"}


# Get quiz question based on difficulty
@app.get("/quiz")
def get_quiz(difficulty: str = "easy"):

    db = SessionLocal()

    question = db.query(Question).filter(
        Question.difficulty == difficulty
    ).first()

    if not question:
        db.close()
        return {"message": "No question found"}

    quiz = {
        "id": question.id,
        "question": question.question,
        "type": question.type,
        "options": question.options,
        "difficulty": question.difficulty
    }

    db.close()

    return quiz


# Submit answer
@app.post("/submit-answer")
def submit_answer(question_id: int, answer: str, student_id: int = 1):

    db = SessionLocal()

    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    if not question:
        db.close()
        return {"error": "Question not found"}

    correct = question.answer == answer

    # Save student answer
    student_answer = StudentAnswer(
        student_id=student_id,
        question_id=question_id,
        answer=answer,
        correct=correct
    )

    db.add(student_answer)
    db.commit()

    # Adaptive difficulty logic
    if correct:
        if question.difficulty == "easy":
            next_difficulty = "medium"
        elif question.difficulty == "medium":
            next_difficulty = "hard"
        else:
            next_difficulty = "hard"
    else:
        if question.difficulty == "hard":
            next_difficulty = "medium"
        elif question.difficulty == "medium":
            next_difficulty = "easy"
        else:
            next_difficulty = "easy"

    db.close()

    return {
        "question_id": question_id,
        "your_answer": answer,
        "correct_answer": question.answer,
        "is_correct": correct,
        "next_difficulty": next_difficulty
    }


# Get student score
@app.get("/student-score")
def student_score(student_id: int = 1):

    db = SessionLocal()

    answers = db.query(StudentAnswer).filter(
        StudentAnswer.student_id == student_id
    ).all()

    total = len(answers)
    correct = sum(1 for a in answers if a.correct)

    db.close()

    return {
        "student_id": student_id,
        "total_questions_attempted": total,
        "correct_answers": correct,
        "score_percentage": (correct / total * 100) if total > 0 else 0
    }