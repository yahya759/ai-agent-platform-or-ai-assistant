# from langchain_openai import ChatOpenAI
# from langchain_core.messages import HumanMessage, SystemMessage

# llm = ChatOpenAI(
#     model="stepfun/step-3.5-flash:free",
#     openai_api_key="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",
#     openai_api_base="https://openrouter.ai/api/v1"
# )

# messages = [
#     SystemMessage(content="You are a helpful AI assistant."),
#     HumanMessage(content="What is the best meal for athletes?")
# ]
# # invoke: هي الدالة التي ترسل كل المعلومات السابقة للنموذج وتنتظر الرد.
# response = llm.invoke(messages)
# print(response.content)



# =========================== have momery usage ===========================


from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from config import get_openrouter_api_key

llm = ChatOpenAI(
    model="stepfun/step-3.5-flash:free",
    openai_api_key=get_openrouter_api_key(),
    openai_api_base="https://openrouter.ai/api/v1"
)

# هاد هو الـ Memory — قائمة تحفظ المحادثة
history = [
    SystemMessage(content="You are a AI assistant.")
]

def chat(message):
    history.append(HumanMessage(content=message))
    response = llm.invoke(history)
    history.append(AIMessage(content=response.content))
    return response.content

# جرّب
print(chat("my name is ahmed"))
print("---")
print(chat("what is my name?"))