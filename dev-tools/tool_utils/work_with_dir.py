import shutil
from datetime import datetime
from pathlib import Path

from settings import DIR_TEST_DOCKER, PATH_FOLDER_DEV_CONTAINER, CURRENT_FOLDER_FILE


def create_timestamp_folder(base_dir: str) -> Path | None:
    """
    Tạo folder mới trong base_dir với tên test_dd-mm-yyyy_HH-MM-SS
    Trả về Path của folder nếu thành công, None nếu lỗi
    """
    try:
        base_dir = Path(base_dir).resolve()
        base_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
        folder_path = base_dir / f"test_{timestamp}"
        folder_path.mkdir(exist_ok=False)

        print(f"Đã tạo folder: {folder_path}")

        # Ghi folder path vào file
        info_file = CURRENT_FOLDER_FILE.resolve()
        info_file.parent.mkdir(parents=True, exist_ok=True)
        with open(info_file, "w", encoding="utf-8") as f:
            f.write(str(folder_path))
        print(f"Đã ghi folder path vào test.txt: {folder_path}")

        return folder_path

    except Exception as e:
        print(f"Lỗi khi tạo folder: {e}")
        return None


def copy_path(src_abs: str, dst_abs: str, copy_subfolders: bool = True) -> bool:
    """
    Copy file hoặc folder từ src_abs sang dst_abs
    """
    try:
        src_path = Path(src_abs).resolve()
        dst_path = Path(dst_abs).resolve()

        if not src_path.exists():
            raise FileNotFoundError(f"Source không tồn tại: {src_path}")

        if src_path.is_file():
            dst_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_path, dst_path)
            print(f"Đã copy file: {src_path} → {dst_path}")

        elif src_path.is_dir():
            if copy_subfolders:
                shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
                print(f"Đã copy folder: {src_path} → {dst_path}")
            else:
                dst_path.mkdir(parents=True, exist_ok=True)
                for item in src_path.iterdir():
                    if item.is_file():
                        shutil.copy2(item, dst_path)
                        print(f"Đã copy file: {item} → {dst_path}")
        else:
            raise ValueError(f"Source không phải file hay folder hợp lệ: {src_path}")

        return True

    except Exception as e:
        print(f"Lỗi khi copy: {e}")
        return False


def make_path_docker_testVscode():
    # Tạo folder mới theo timestamp
    folder_path = create_timestamp_folder(DIR_TEST_DOCKER)
    if not folder_path:
        return None  # Trả về None nếu lỗi

    # Copy toàn bộ PATH_FOLDER_DEV_CONTAINER vào folder mới
    dst_path = folder_path / Path(PATH_FOLDER_DEV_CONTAINER).name
    copy_path(PATH_FOLDER_DEV_CONTAINER, dst_path)

    return folder_path