from pathlib import Path

from settings import CURRENT_FOLDER
from tool_utils.work_with_vscode import open_vscode, wait_and_click_button
from tool_utils.work_with_dir import make_path_docker_testVscode

IMAGE_PATH = Path(__file__).resolve().parents[1] / "image" / "img.png"

def create_new_folder_container():
    make_path_docker_testVscode()
    open_vscode(CURRENT_FOLDER)
    wait_and_click_button(str(IMAGE_PATH))


create_new_folder_container()