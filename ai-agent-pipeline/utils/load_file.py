
def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
def escape_curly(text: str) -> str:
    return text.replace("{", "{{").replace("}", "}}")
# factory/file_reader.py
import json
from pathlib import Path
from typing import Union, Dict, Any, Optional

def read_md(file_path: Union[str, Path]) -> str:
    """Đọc file .md và trả về string"""
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File không tồn tại: {file_path}")
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read().strip()

def read_json(file_path: Union[str, Path]) -> Dict[str, Any]:
    """Đọc file .json và trả về dict"""
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File không tồn tại: {file_path}")
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_md(file_path: Union[str, Path], content: str) -> None:
    """Ghi file .md"""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

def write_json(file_path: Union[str, Path], data: Dict[str, Any]) -> None:
    """Ghi file .json"""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
