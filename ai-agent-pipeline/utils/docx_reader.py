import docx
import os


def extract_text_from_docx(file_path):
        """
        Đọc toàn bộ text từ paragraph và table trong file docx.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        doc = docx.Document(file_path)
        full_text = []

        # Lấy text từ các đoạn văn
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text.strip())

        # Lấy text từ các bảng (nếu người dùng kẻ bảng mô tả)
        for table in doc.tables:
            for row in table.rows:
                row_data = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_data:
                    full_text.append(" | ".join(row_data))

        return "\n".join(full_text)

