import subprocess
from pathlib import Path
import cv2
import numpy as np
import pyautogui
import time


def open_vscode(path: str):
    target_path = Path(path).resolve()

    # Dùng 'code' trực tiếp, không cần qua powershell để tránh tầng trung gian phức tạp
    # shell=True giúp Windows hiểu lệnh 'code' từ biến môi trường
    command = f"code \"{target_path}\""

    print(f"[INFO] Dang mo VS Code tai: {target_path}...")

    try:
        # SỬ DỤNG POPEN THAY VÌ RUN
        subprocess.Popen(
            command,
            shell=True,  # Quan trọng: Cho phép chạy lệnh shell (cmd/powershell ngầm)
            stdout=subprocess.DEVNULL,  # Ngắt kết nối đầu ra để Python không chờ đọc dữ liệu
            stderr=subprocess.DEVNULL  # Ngắt kết nối báo lỗi
        )
        # Python sẽ chạy xuống dòng này NGAY LẬP TỨC mà không đợi VS Code
        print(f"[SUCCESS] Lenh mo da duoc gui di.")

    except Exception as e:
        print(f"[ERROR] Khong the khoi dong VS Code: {e}")

def wait_and_click_button(
    button_image_path: str,
    timeout: float = 20.0,
    interval: float = 0.5,
    threshold: float = 0.85
):

    start_time = time.time()

    while True:
        elapsed = time.time() - start_time
        if elapsed > timeout:
            print("⏱️ Timeout — không tìm thấy nút")
            return False

        # Chụp màn hình
        screenshot = pyautogui.screenshot()
        screen = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

        # Load template
        button = cv2.imread(button_image_path, cv2.IMREAD_COLOR)

        result = cv2.matchTemplate(screen, button, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)

        print(f"[{elapsed:05.2f}s] match={max_val:.3f}")

        if max_val >= threshold:
            h, w = button.shape[:2]
            x = max_loc[0] + w // 2
            y = max_loc[1] + h // 2

            pyautogui.moveTo(x, y, duration=0.2)
            pyautogui.click()

            print("✅ Đã click nút")
            return True

        time.sleep(interval)

