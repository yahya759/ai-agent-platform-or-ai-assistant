from langchain_openai import ChatOpenAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
from config import get_openrouter_api_key, get_pdf_path

llm = ChatOpenAI(
    model="meta-llama/llama-3.3-70b-instruct:free",
    openai_api_key=get_openrouter_api_key(),
    openai_api_base="https://openrouter.ai/api/v1"
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

loader = PyPDFLoader(get_pdf_path())
pages = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(pages)

db = FAISS.from_documents(chunks, embeddings)

chain = RetrievalQA.from_chain_type(llm=llm, retriever=db.as_retriever())

result = chain.invoke({"query": "what are Yahya skills?"})
print(result["result"])