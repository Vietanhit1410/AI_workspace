from settings import CURRENT_FOLDER
from tool_utils.work_with_docker.DockerSandbox import DockerSandbox

sandbox = DockerSandbox(CURRENT_FOLDER)


def _execute_lifecycle(shell_command: str) -> bool:
    """
    Hàm nội bộ chịu trách nhiệm quản lý vòng đời của Sandbox:
    Start -> Execute -> Stop -> Return Result
    """
    if not sandbox.start():
        return False

    exit_code, output = sandbox.execute_command([
                         "sh", "-c", shell_command
                          ])
    sandbox.stop()
    return exit_code == 0


def write_file(file_path: str, content: str) -> bool:
    safe_content = content.replace('"', '\\"')
    cmd = f'echo "{safe_content}" > {file_path}'
    return _execute_lifecycle(cmd)


def append_file(file_path: str, content: str) -> bool:
    safe_content = content.replace('"', '\\"')
    cmd = f'echo "{safe_content}" >> {file_path}'
    return _execute_lifecycle(cmd)


def folder_exists(path: str) -> bool:
    cmd = f'[ -d {path} ]'
    return _execute_lifecycle(cmd)


def file_exists(path: str) -> bool:
    cmd = f'[ -f {path} ]'
    return _execute_lifecycle(cmd)


def create_folder(folder_path: str) -> bool:
    cmd = f'mkdir -p {folder_path}'
    return _execute_lifecycle(cmd)


def create_file(file_path: str) -> bool:
    cmd = f'touch {file_path}'
    return _execute_lifecycle(cmd)


def folder_is_empty(path: str) -> bool:
    # Logic phức tạp hơn vẫn có thể truyền vào dưới dạng string
    cmd = f'[ -d {path} ] && [ -z "$(ls -A {path})" ]'
    return _execute_lifecycle(cmd)