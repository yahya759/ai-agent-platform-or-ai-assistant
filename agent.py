import requests
import psycopg2
from config import get_openrouter_api_key, get_db_config

API_KEY = get_openrouter_api_key()

SCHEMA = """
جدول appointments: id, profile_id, client_name, service_name, start_time, end_time, status
جدول services: id, name, category
"""

def get_connection():
    db_config = get_db_config()
    return psycopg2.connect(**db_config)

def query_database(sql):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    return [dict(zip(columns, row)) for row in rows]

def ask_ai(messages):
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "stepfun/step-3.5-flash:free",
            "messages": messages
        }
    )
    return response.json()["choices"][0]["message"]["content"].strip()

def agent(question):
    # خطوة 1: AI يقرر شو يستخدم
    decision = ask_ai([
        {
            "role": "system",
            "content": """عندك toolين:
1. database — للأسئلة عن المواعيد والخدمات
2. general — للأسئلة العامة

رجع كلمة واحدة بس: database أو general"""
        },
        {"role": "user", "content": question}
    ])

    print(f"🤖 Agent قرر يستخدم: {decision}")

    if "database" in decision.lower():
        # خطوة 2: اكتب SQL
        sql = ask_ai([
            {
                "role": "system",
                "content": f"حول السؤال لـ SQL فقط بدون شرح:\n{SCHEMA}"
            },
            {"role": "user", "content": question}
        ])
        print(f"📝 SQL: {sql}")

        # خطوة 3: شغّل SQL
        data = query_database(sql)

        # خطوة 4: جواب طبيعي
        answer = ask_ai([
            {
                "role": "system",
                "content": "حول الداتا لجواب عربي طبيعي بجملة أو جملتين"
            },
            {
                "role": "user",
                "content": f"السؤال: {question}\nالداتا: {data}"
            }
        ])
    else:
        answer = ask_ai([
            {"role": "user", "content": question}
        ])

    return answer

# جرّب
print(agent("كم موعد عندي هاد الأسبوع؟"))
print("---")
print(agent("شو هو الذكاء الاصطناعي؟"))

# لتشغيل هذا الكود في الطرفية (terminal) يمكنك حفظ الملف مثلاً باسم agent.py ثم تشغيله بالأمر التالي:
# في موجه الأوامر (Command Prompt) أو الـ Terminal، انتقل لمجلد الملف ثم اكتب:
# 
#    python agent.py
# 
# تأكد أن عندك بايثون منصب على جهازك.
# إذا كان عندك أكثر من نسخة بايثون، قد تحتاج تكتب:
# 
#    python3 agent.py
#
# أي استفسار آخر؟ 😊

# الأمر الخاص بالانتقال إلى مجلد Desktop في الطرفية (Terminal) هو:
