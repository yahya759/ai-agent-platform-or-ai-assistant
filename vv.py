from fastapi import FastAPI
import requests
from config import get_openrouter_api_key

app = FastAPI()

API_KEY = get_openrouter_api_key()

@app.post("/ask")
def ask(question: str):
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "stepfun/step-3.5-flash:free",
            "messages": [
                {"role": "user", "content": question}
            ]
        }
    )
    return {"answer": response.json()["choices"][0]["message"]["content"]}



    # للذهاب إلى سطح المكتب باستخدام موجه الأوامر يمكنك كتابة:
    # cd Desktop
    #
    # وفي نظام ويندوز تأكد من أنك في مجلد المستخدم أولاً:
    # cd %USERPROFILE%\Desktop
    #
    # أو بالعربي:
    # اكتب الأمر التالي في موجه الأوامر (cmd):
    # cd Desktop
    #
    # وإذا لم تكن في مجلد المستخدم:
    # cd C:\Users\اسم_المستخدم\Desktop