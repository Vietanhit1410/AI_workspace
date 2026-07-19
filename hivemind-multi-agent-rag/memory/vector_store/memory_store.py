import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

# --- CẤU HÌNH ---
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, "../../"))
db_path = os.path.join(project_root, "chroma_db_store")

# Khởi tạo Embedding
embedding_func = OllamaEmbeddings(
    model="nomic-embed-text",
    base_url="http://localhost:11434",
    # Thêm timeout để tránh lỗi ngắt kết nối nếu máy chậm
    client_kwargs={"timeout": 120}
)

vector_db = Chroma(
    collection_name="project_hivemind",
    embedding_function=embedding_func,
    persist_directory=db_path
)


def save_to_memory(text_content, source="research"):
    """Lưu kiến thức vào DB (Có bảo vệ chống Crash)"""
    if not text_content or len(text_content) < 10:
        return "Nội dung quá ngắn."

    print(f"--- 💾 Đang lưu vào bộ nhớ ({len(text_content)} chars)... ---")

    try:
        doc = Document(
            page_content=text_content,
            metadata={"source": source}
        )
        vector_db.add_documents([doc])
        return "Đã lưu thành công."

    except Exception as e:
        # Quan trọng: In lỗi ra nhưng KHÔNG làm sập chương trình
        print(f"⚠️ LỖI DATABASE: {str(e)}")
        return "Lỗi lưu DB (Nhưng vẫn trả lời User được)."


def search_memory(query, k=3):
    """Tìm kiếm kiến thức"""
    print(f"--- 🧠 Đang nhớ lại về: {query[:50]}... ---")
    try:
        results = vector_db.similarity_search(query, k=k)
        if not results: return ""
        context_str = "\n\n".join([f"[Nguồn: {d.metadata.get('source', 'unk')}]\n{d.page_content}" for d in results])
        return context_str
    except Exception as e:
        print(f"⚠️ LỖI SEARCH DB: {str(e)}")
        return ""