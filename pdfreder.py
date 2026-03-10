import pdfplumber
import requests
import numpy as np
from config import get_openrouter_api_key, get_pdf_path

API_KEY = get_openrouter_api_key()

# خطوة 1: اقرأ الـ PDF
def read_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

# خطوة 2: قسّم لأجزاء
def split_text(text, chunk_size=300):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks

# خطوة 3: دور على أقرب جزء للسؤال
def find_best_chunk(question, chunks):
    question_words = set(question.split())
    best = ""
    best_score = 0
    for chunk in chunks:
        chunk_words = set(chunk.split())
        score = len(question_words & chunk_words)
        if score > best_score:
            best_score = score
            best = chunk
    return best

# تشغيل
pdf_text = read_pdf(get_pdf_path())
chunks = split_text(pdf_text)
print(f"✅ تم تقسيم الـ CV لـ {len(chunks)} أجزاء")

question = input("📝  ask me anything about the pdf (your question): ")
context = find_best_chunk(question, chunks)

# خطوة 4: AI يجاوب
response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "stepfun/step-3.5-flash:free",
        "messages": [
            {
                "role": "system",
                "content": f"أجب على السؤال من هاد النص فقط:\n{context}"
            },
            {"role": "user", "content": question}
        ]
    }
)

print("\n🤖 الجواب:")
print(response.json()["choices"][0]["message"]["content"])