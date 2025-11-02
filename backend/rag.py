from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import json


def load_and_split_documents(pdf_data_path, chunk_size=512, chunk_overlap=100):
    loader = DirectoryLoader(pdf_data_path, glob="*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = text_splitter.split_documents(documents)
    return chunks

def embed_and_save(chunks, vector_db_path, embedding_model_name="sentence-transformers/all-MiniLM-L6-v2"):
    embedding_model = HuggingFaceEmbeddings(model_name=embedding_model_name, model_kwargs={'device': 'cpu'},)
    db = FAISS.from_documents(chunks, embedding_model)
    db.save_local(vector_db_path)
    return db


pdf_data_path = "./data"  
vector_db_path = "./vectorstores/db_faiss"
chunks = load_and_split_documents(pdf_data_path)
db = embed_and_save(chunks, vector_db_path)

import json


def docstojson(docs: list[dict]):
    docs = [dict(title=doc.metadata.get("source", ""), content=doc.page_content) for doc in docs]
    if len(docs) == 0:
        docs = [{'title': '', 'content': 'Em xin lỗi, em không có thông tin về câu hỏi của anh chị.'}]
    return json.dumps({"search_result": docs}, ensure_ascii=False)


def kb_search(query: str, topk: int = 3):
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2",model_kwargs={'device': 'cuda'},
    encode_kwargs={'batch_size': 8} )
    db = FAISS.load_local("vectorstores/db_faiss", embedding_model, allow_dangerous_deserialization=True)
    docs = db.similarity_search(query, k=topk)
    return docs