# AI Workspace

Thư mục `AI` hiện chứa hai dự án con:

- `ai-agent-pipeline/`: pipeline Python theo kiểu agent, nhận yêu cầu đầu vào và sinh ra bộ tài liệu phân tích theo từng bước.
- `dev-tools/`: bộ tiện ích hỗ trợ test Docker, quản lý thư mục làm việc và các thao tác phụ trợ cho môi trường phát triển.
- `hivemind-multi-agent-rag/`: hệ thống multi-agent local LLM kết hợp RAG, chain orchestration và Chainlit.

## Dự án nổi bật

- `hivemind-multi-agent-rag/`: nghiên cứu Local LLM với Ollama, RAG, Tool Calling bằng Python và chạy kiểm thử trong Docker.

## Mục tiêu tổ chức

Mỗi thư mục con tự quản lý file nháp và file sinh ra của riêng mình để tránh làm bẩn Git:

- `ai-agent-pipeline/.gitignore` giữ lại mã nguồn, bỏ qua output sinh ra, log và môi trường cục bộ.
- `dev-tools/.gitignore` giữ lại code tiện ích, bỏ qua cache, IDE settings và trạng thái máy cá nhân.

## Cách chạy `ai-agent-pipeline`

Vào thư mục `ai-agent-pipeline` rồi chạy:

```bash
python main.py
```

Pipeline sẽ đọc yêu cầu từ `inputs/`, gọi các agent trong `agents/` và xuất kết quả vào `outputs/`.

Các agent xuất file thông qua helper trong `ulti/load_file.py`:

- `write_json(...)` cho dữ liệu cấu trúc.
- `write_md(...)` cho tài liệu markdown.

## Cách test bằng Docker

Nếu muốn kiểm thử môi trường sạch, hãy dùng Docker theo kiểu mount workspace vào container.

Ví dụ với `ai-agent-pipeline`:

```bash
docker build -t noname-test .
docker run --rm -v ${PWD}:/app -w /app noname-test python main.py
```

Trên Windows PowerShell, nếu biến `${PWD}` không phù hợp thì dùng đường dẫn tuyệt đối của thư mục dự án.

## Ghi chú cho `dev-tools`

`dev-tools/settings.py` và một số helper hiện đang dùng đường dẫn máy cục bộ để đọc file trạng thái trong `info_session/`. Khi chuyển máy hoặc đưa vào môi trường sạch, hãy kiểm tra lại các đường dẫn này trước khi test Docker.
