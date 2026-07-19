# task/idea/run_idea.py
from langchain_ollama import ChatOllama

from agents.strict_agent import StrictAgent
from utils.load_file import load_file, read_md, read_json

final_package_agent = StrictAgent(
    ChatOllama(model="qwen2.5:7b", num_predict=-1, num_ctx=8192, keep_alive=0, temperature=0.1, top_k=10, top_p=0.37),
    load_file("prompts/prompt_05_doc_writer.txt"),
    {}
)
user_msg_5 = user_msg = f"""
    HÃY TỔNG HỢP BỘ TÀI LIỆU KỸ THUẬT (SOFTWARE DESIGN DOCUMENT - SDD) CHO DỰ ÁN NÀY.

    Dưới đây là các mảnh ghép rời rạc được thiết kế bởi các kỹ sư (Model 0 - Model 4).
    Nhiệm vụ của bạn là ghép chúng lại thành một tài liệu duy nhất, mạch lạc, chuyên nghiệp.

    === INPUT 1: TỔNG QUAN & YÊU CẦU (REQ) ===
    {str(read_json("outputs/step_00_requirements.json"))}

    === INPUT 2: KIẾN TRÚC TỔNG THỂ (HLD) ===
    {read_md("outputs/step_01_high_level_design.md")}

    === INPUT 3: CHI TIẾT KỸ THUẬT (DATABASE & API) ===
    {read_md("outputs/step_02a_database_schema.md")}
    ---
    {read_md("outputs/step_02b_api_specification.md")}

    === INPUT 4: LOGIC NGHIỆP VỤ (BUSINESS RULES) ===
    {read_md("outputs/step_02c_business_logic.md")}

    === INPUT 5: ĐẢM BẢO CHẤT LƯỢNG (RISK & TEST) ===
    {read_md("outputs/step_03_risk_report.md")}
    ---
    {read_md("outputs/step_04_test_plan.md")}

    ----------------------------------------------------------------
    YÊU CẦU ĐẶC BIỆT KHI TỔNG HỢP:
    1. **Traceability Matrix:** BẮT BUỘC phải tạo bảng tham chiếu chéo ở cuối tài liệu (Feature -> Rule -> DB -> API -> Test Case). Đây là phần quan trọng nhất.
    2. **Tone & Style:** Sử dụng văn phong kỹ thuật (Technical Writing). Loại bỏ các đoạn hội thoại thừa (như "Chào bạn", "Dưới đây là kết quả"). Chỉ giữ lại nội dung chuyên môn.
    3. **Formatting:** Đánh lại số thứ tự các mục (Heading 1, 1.1, 1.2...) sao cho thống nhất từ đầu đến cuối.
    """
