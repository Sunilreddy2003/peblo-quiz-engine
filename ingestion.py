import pdfplumber
from database import SessionLocal
from models import Chunk


def extract_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    return text


def chunk_text(text, chunk_size=200):

    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)

    return chunks


def save_chunks(chunks):

    db = SessionLocal()

    for chunk in chunks:
        new_chunk = Chunk(text=chunk)
        db.add(new_chunk)

    db.commit()
    db.close()


def process_pdf(pdf_path):

    print("Processing:", pdf_path)

    text = extract_text(pdf_path)

    chunks = chunk_text(text)

    print("Chunks created:", len(chunks))

    save_chunks(chunks)

    print("Saved to database\n")


if __name__ == "__main__":

    pdf_files = [
        "peblo_pdf_grade1_math_numbers.pdf",
        "peblo_pdf_grade4_english_grammar.pdf",
        "peblo_pdf_grade3_science_plants_animals.pdf"
    ]

    for pdf in pdf_files:
        process_pdf(pdf)