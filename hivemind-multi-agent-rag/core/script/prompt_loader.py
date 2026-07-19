import yaml
import os

# Tính toán đường dẫn đến file config/prompts.yaml từ file này
# File này ở: core/script/prompt_loader.py -> Cha là core -> Cha là root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
YAML_PATH = os.path.join(BASE_DIR, "config", "prompts.yaml")


def load_prompts():
    if not os.path.exists(YAML_PATH):
        # Fallback nếu chưa tạo file yaml
        print(f"⚠️ Cảnh báo: Không tìm thấy {YAML_PATH}. Dùng prompt mặc định.")
        return {
            "mother_agent": "Bạn là Supervisor.",
            "coder_agent": "Bạn là Coder.",
            "research_agent": "Bạn là Researcher."
        }

    with open(YAML_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


# Biến global để các file khác import dùng luôn
PROMPTS = load_prompts()