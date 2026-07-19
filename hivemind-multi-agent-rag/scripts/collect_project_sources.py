import os

project_dir = "D:/MyProject/AI/hivemind-multi-agent-rag"
output_file = "project_sources_dump.txt"

# Danh sách folder và file cần bỏ
ignore_dirs = {'.git', '__pycache__', 'node_modules', '.venv', '.idea', 'build', 'dist', '.vscode'}
ignore_files = {'.env', '.gitignore'}

with open(output_file, "w", encoding="utf-8") as f_out:
    for root, dirs, files in os.walk(project_dir):
        # Bỏ các folder không muốn vào
        dirs[:] = [d for d in dirs if d not in ignore_dirs and not d.startswith('.')]

        for file in files:
            # Bỏ file ẩn và file không muốn
            if file.startswith('.') or file in ignore_files:
                continue
            if file.endswith((".py", ".js", ".java")):
                path = os.path.join(root, file)
                f_out.write(f"\n# ===== {file} =====\n")
                with open(path, "r", encoding="utf-8") as f_in:
                    f_out.write(f_in.read())
