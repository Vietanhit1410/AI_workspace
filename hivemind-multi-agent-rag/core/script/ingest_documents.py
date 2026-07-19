# ingest_documents.py (Chạy 1 lần để nạp kiến thức)
from langchain_community.document_loaders import TextLoader, DirectoryLoader

from memory.vector_store.memory_store import vector_db


def load_documents(folder_path):
    # Load tất cả file .txt hoặc .md hoặc .py trong folder
    loader = DirectoryLoader(folder_path, glob="**/*.txt", loader_cls=TextLoader)
    docs = loader.load()

    # Chia nhỏ văn bản nếu file quá dài (Splitting) - Rất quan trọng
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)

    # Lưu vào ChromaDB
    vector_db.add_documents(splits)
    print(f"Đã nạp xong {len(splits)} đoạn kiến thức vào não AI!")

# Chạy lệnh này:
load_documents("./tai_lieu_noi_bo")