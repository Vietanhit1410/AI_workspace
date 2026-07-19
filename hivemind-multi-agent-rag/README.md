# HiveMind Multi-Agent RAG

HiveMind Multi-Agent RAG là hệ thống nghiên cứu Local LLM dùng Ollama, kết hợp RAG, chain-based orchestration và giao diện chat để xử lý yêu cầu người dùng theo luồng điều phối rõ ràng.

## Công nghệ chính

- Python
- LangGraph / chain orchestration
- Ollama
- ChromaDB
- Tavily Search
- Chainlit
- Docker

## Chức năng chính

- Supervisor điều phối luồng giữa các agent chuyên trách.
- Researcher truy xuất thông tin từ web và lưu kết quả vào bộ nhớ vector.
- Coder khai thác ngữ cảnh từ memory để hỗ trợ sinh nội dung kỹ thuật.
- IoT Specialist xử lý các tác vụ chuyên biệt trong luồng hội thoại.
- Giao diện chat được xây dựng bằng Chainlit.
- Tool Calling bằng Python cho phép mô hình gọi các hàm tự viết và chạy trong môi trường Docker khi cần cô lập.
- RAG được dùng để truy xuất và tổng hợp thông tin từ tài liệu tự cung cấp, phục vụ trả lời theo ngữ cảnh.

## Cấu trúc dự án

- `app.py`: điểm chạy CLI của hệ thống.
- `ui/chat_app.py`: giao diện Chainlit.
- `agents/`: các agent điều phối và worker.
- `core/`: LLM factory, graph, loader và các tiện ích lõi.
- `memory/vector_store/`: lớp lưu và truy xuất tri thức với ChromaDB.
- `config/prompts.yaml`: prompt cấu hình cho các agent.
- `scripts/collect_project_sources.py`: tiện ích gom mã nguồn để phục vụ kiểm tra hoặc review.

## Chạy dự án

Chạy chế độ CLI:

```bash
python app.py
```

Chạy giao diện Chainlit:

```bash
chainlit run ui/chat_app.py -w
```

Nếu cần nạp tài liệu cho RAG, dùng script trong `core/script/ingest_documents.py`.

## Mô tả ngắn cho CV

Xây dựng hệ thống nghiên cứu Local LLM bằng Python, kết hợp Ollama, RAG, Tool Calling, ChromaDB, Tavily Search và Chainlit để điều phối tác vụ, truy xuất tri thức theo ngữ cảnh và phản hồi qua giao diện chat.
