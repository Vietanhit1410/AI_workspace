# AI Agent Pipeline

AI Agent Pipeline là một pipeline Python theo kiểu agent, nhận yêu cầu đầu vào rồi sinh ra chuỗi tài liệu phân tích theo từng bước.

## Cấu trúc chính

- `main.py`: điểm chạy của pipeline.
- `agents/`: các agent theo từng bước, mỗi file xử lý một pha của quy trình.
- `utils/load_file.py`: lớp tiện ích đọc/ghi file, đây là “tool” để agent xuất kết quả ra đĩa.
- `inputs/`: dữ liệu đầu vào thô.
- `outputs/`: tài liệu được agent sinh ra sau khi chạy.
- `logs/`: log chạy cục bộ, không cần đưa lên Git.

## Cách agent hoạt động

Luồng chuẩn là:

1. Đọc yêu cầu từ `inputs/user_request_raw.txt`.
2. Gọi từng agent trong thư mục `agents/` để xử lý theo bước.
3. Dùng các hàm trong `utils/load_file.py` để xuất kết quả:
   - `write_json(...)` cho dữ liệu có cấu trúc.
   - `write_md(...)` cho các tài liệu markdown.
4. Ghi kết quả vào `outputs/step_*.json` hoặc `outputs/step_*.md`.

Nếu bạn muốn thêm agent mới, hãy giữ nguyên quy ước này để pipeline dễ nối tiếp và dễ kiểm thử.

## Chạy cục bộ

Chạy trực tiếp bằng Python:

```bash
python main.py
```

Kết quả sẽ được ghi vào thư mục `outputs/`.

## Kiểm thử bằng Docker

Docker nên được dùng để kiểm thử môi trường sạch, tránh phụ thuộc vào máy local.

Ví dụ quy trình test:

```bash
docker build -t noname-test .
docker run --rm -v ${PWD}:/app -w /app noname-test python main.py
```

Trên Windows PowerShell, nếu `${PWD}` không được nhận đúng, hãy thay bằng đường dẫn tuyệt đối của workspace.

Nếu dự án chưa có `Dockerfile`, hãy tạo một image Python tối thiểu rồi mount toàn bộ workspace vào container để chạy `main.py`.

## Ghi chú

- Các file trong `outputs/` và `logs/` là dữ liệu sinh ra khi chạy chương trình nên được bỏ qua trong Git.
- Các file môi trường cục bộ như `.venv/`, `.idea/`, `.vscode/` cũng không nên commit.
