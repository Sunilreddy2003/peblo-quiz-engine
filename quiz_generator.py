from database import SessionLocal
from models import Chunk, Question


def generate_questions_from_chunk(text):

    questions = []

    # Easy question
    questions.append({
        "question": f"What is the main idea of the following text?\n{text[:100]}",
        "type": "MCQ",
        "options": "A,B,C,D",
        "answer": "A",
        "difficulty": "easy"
    })

    # Medium question
    questions.append({
        "question": f"Explain the concept described in this text:\n{text[:120]}",
        "type": "SHORT",
        "options": "",
        "answer": "Explanation",
        "difficulty": "medium"
    })

    # Hard question
    questions.append({
        "question": f"Analyze the information given in this passage:\n{text[:150]}",
        "type": "LONG",
        "options": "",
        "answer": "Detailed explanation",
        "difficulty": "hard"
    })

    return questions


def generate_quiz():

    db = SessionLocal()

    chunks = db.query(Chunk).all()

    if not chunks:
        print("No chunks found in database")
        return

    for chunk in chunks:

        questions = generate_questions_from_chunk(chunk.text)

        for q in questions:

            new_question = Question(
                chunk_id=chunk.id,
                question=q["question"],
                type=q["type"],
                options=q["options"],
                answer=q["answer"],
                difficulty=q["difficulty"]
            )

            db.add(new_question)

    db.commit()
    db.close()

    print("Quiz questions generated successfully")


if __name__ == "__main__":
    generate_quiz()