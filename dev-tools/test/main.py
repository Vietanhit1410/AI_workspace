import os
import shutil
from pathlib import Path

from settings import DIR_TEST_DOCKER, NAME_IMAGE
from tool_utils.work_with_docker.DockerSandbox import DockerSandbox

# 1. Chuẩn bị thư mục dữ liệu trên Host
HOST_DATA_DIR = Path(DIR_TEST_DOCKER)

if os.path.exists(HOST_DATA_DIR):
    shutil.rmtree(HOST_DATA_DIR)
os.makedirs(HOST_DATA_DIR)

# Tạo script mẫu
code_content = """
import os
import sys
print(f"--- Container Info ---")
print(f"Working Dir: {os.getcwd()}")
print(f"Python: {sys.version.split()[0]}")
"""

with open(HOST_DATA_DIR / "script.py", "w", encoding="utf-8") as f:
    f.write(code_content)

print(f"\n[HOST] Thư mục test: {HOST_DATA_DIR}\n")

# 2. Bắt đầu Sandbox
print(">>> BẮT ĐẦU SANDBOX WORKFLOW <<<\n")

try:
    # Bạn có thể truyền resource_limits để ghi đè mặc định
    # Đảm bảo mem_limit có đơn vị 'm' hoặc 'g'

    with DockerSandbox(host_path=str(HOST_DATA_DIR),auto_remove=True,) as sandbox:

        print("\n--- [TEST 1] Thực thi script ---")
        exit_code, output = sandbox.execute_command(['python', 'script.py'])

        if exit_code == 0:
            print("✅ Thành công!")
            print(output)
        else:
            print(f"❌ Thất bại (Exit {exit_code})")
            print(output)

except Exception as e:
    print(f"\n❌ LỖI SANDBOX: {e}")

print("\n>>> KẾT THÚC DEMO <<<")