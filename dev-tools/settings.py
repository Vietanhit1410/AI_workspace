from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DIR_TEST_DOCKER = r'D:\vaow\AI_vscode_dev_container'
PATH_FOLDER_DEV_CONTAINER = r"D:\vaow\.devcontainer"

NAME_IMAGE = "mcr.microsoft.com/devcontainers/python:2-3.11-trixie"

CURRENT_FOLDER_FILE = BASE_DIR / "info_session" / "test.txt"
CURRENT_FOLDER = CURRENT_FOLDER_FILE.read_text(encoding="utf-8").strip()
NAME_CURRENT_FOLDER = Path(CURRENT_FOLDER).name

ROOT_DIR_CONTAINER = f'/workspaces/{NAME_CURRENT_FOLDER}'