import shlex
import uuid
from pathlib import Path

import docker
import os
import time
from typing import Optional, Tuple, Dict, Any

# Import logger
from core.logger import get_logger, log_function_call, log_execution_time, log_exceptions

from settings import NAME_IMAGE, ROOT_DIR_CONTAINER


class DockerSandboxError(Exception):
    """Base exception cho DockerSandbox"""
    pass


class ContainerStartError(DockerSandboxError):
    """Lỗi khi khởi động container"""
    pass


class ContainerExecutionError(DockerSandboxError):
    """Lỗi khi thực thi lệnh trong container"""
    pass


class DockerSandbox:
    """Docker Sandbox với logging system"""

    def __init__(
        self,
        host_path: str,
        image_name: str = NAME_IMAGE,
        container_name: Optional[str] = None,
        auto_remove: bool = True,
        resource_limits: Optional[Dict[str, Any]] = None
    ):
        # Khởi tạo logger - chỉ cần 1 dòng!
        self.logger = get_logger(__name__, component="DockerSandbox")

        self._validate_workspace(host_path)
        self.host_path = self._normalize_path(host_path)

        self.client = self._init_docker_client()

        self.container_name = container_name or f"sandbox-{uuid.uuid4().hex[:8]}"
        self.logger.info(f"Initializing DockerSandbox: {self.container_name}")

        self.image_name = image_name
        self._validate_image()

        self.container: Optional[docker.models.containers.Container] = None
        self.working_dir = ROOT_DIR_CONTAINER

        self.auto_remove = auto_remove

        self.resource_limits = resource_limits or {
            'mem_limit': '1024m',
            'cpu_period': 100000,
            'cpu_quota': 80000,
        }


    @log_exceptions()
    def _init_docker_client(self) -> docker.DockerClient:
        """Khởi tạo Docker client"""
        self.logger.debug("Connecting to Docker daemon...")
        try:
            client = docker.from_env()
            self.logger.info("✅ Connected to Docker daemon")
            return client
        except docker.errors.DockerException as e:
            self.logger.error(f"Failed to connect to Docker: {e}")
            raise DockerSandboxError(f"Cannot connect to Docker: {e}")

    def _normalize_path(self, path: str) -> str:
        normalized = Path(path).expanduser().resolve().as_posix()
        self.logger.debug("Normalized path: %s -> %s", path, normalized)
        return normalized

    def _validate_workspace(self, workspace_path: str) -> None:
        """Validate workspace"""
        self.logger.debug(f"Validating workspace: {workspace_path}")

        if not os.path.exists(workspace_path):
            self.logger.error(f"Workspace does not exist: {workspace_path}")
            raise DockerSandboxError(f"Workspace không tồn tại: {workspace_path}")

        if not os.path.isdir(workspace_path):
            self.logger.error(f"Workspace is not a directory: {workspace_path}")
            raise DockerSandboxError(f"Workspace phải là thư mục: {workspace_path}")

        self.logger.info(f"✅ Workspace validated: {workspace_path}")

    def _validate_image(self) -> None:
        """Validate Docker image"""
        self.logger.debug(f"Checking image: {self.image_name}")

        try:
            self.client.images.get(self.image_name)
            self.logger.info(f"✅ Image ready: {self.image_name}")
        except docker.errors.ImageNotFound:
            self.logger.warning(f"Image not found, pulling: {self.image_name}")
            try:
                self.client.images.pull(self.image_name)
                self.logger.info(f"✅ Image pulled: {self.image_name}")
            except Exception as e:
                self.logger.error(f"Failed to pull image: {e}")
                raise DockerSandboxError(f"Cannot pull image: {e}")

    def _cleanup_old_container(self) -> None:
        """Dọn dẹp container cũ"""
        try:
            old_container = self.client.containers.get(self.container_name)
            self.logger.warning(f"Found old container, removing: {self.container_name}")
            old_container.remove(force=True)
            self.logger.info("✅ Old container removed")
        except docker.errors.NotFound:
            self.logger.debug("No old container found")
        except Exception as e:
            self.logger.error(f"Failed to remove old container: {e}")
            raise ContainerStartError(f"Cannot remove old container: {e}")

    @log_execution_time()
    def start(self, timeout: int = 20) -> bool:
        """Khởi động container"""
        self.logger.info(f"🐳 Starting sandbox: {self.container_name}")

        self._cleanup_old_container()

        try:
            self.container = self.client.containers.run(
                self.image_name,
                command="tail -f /dev/null",
                detach=True,
                volumes={
                    self.host_path: {
                        'bind': self.working_dir,
                        'mode': 'rw'
                    }
                },
                working_dir=self.working_dir,
                name=self.container_name,
                auto_remove=self.auto_remove,
                **self.resource_limits,
                network_mode='bridge',
            )

            if not self._wait_for_ready(timeout):
                raise ContainerStartError(f"Container not ready after {timeout}s")

            self.logger.info(
                f"✅ Sandbox ready!\n"
                f"   Container: {self.container_name}\n"
                f"   Workspace: {self.working_dir}"
            )
            return True

        except Exception as e:
            self.logger.error(f"Failed to start container: {e}")
            raise ContainerStartError(f"Cannot start container: {e}")

    def _wait_for_ready(self, timeout: int) -> bool:
        """Đợi container sẵn sàng"""
        self.logger.debug("Waiting for container to be ready...")
        start_time = time.time()

        while time.time() - start_time < timeout:
            try:
                self.container.reload()
                if self.container.status == 'running':
                    exit_code, _ = self.execute_command(['echo', 'ready'])
                    if exit_code == 0:
                        self.logger.debug("Container is ready")
                        return True
            except Exception as e:
                self.logger.debug(f"Still waiting... {e}")

            time.sleep(0.5)

        self.logger.error(f"Container not ready after {timeout}s")
        return False

    import shlex
    import uuid

    @log_function_call()
    def execute_command(
            self,
            cmd: list,
            stdin_data: Optional[str] = None,
            timeout: Optional[int] = 30,
            workdir: Optional[str] = None
    ) -> Tuple[int, str]:

        if not self.container:
            raise ContainerExecutionError("Container chưa được khởi động")

        final_workdir = workdir or self.working_dir
        self.logger.debug(f"Executing: {' '.join(cmd)} in {final_workdir}")

        try:
            if stdin_data:
                tmp = f"/tmp/stdin_{uuid.uuid4().hex}"
                safe_cmd = " ".join(map(shlex.quote, cmd))

                full_cmd = [
                    "sh", "-c",
                    f"""
                        cat > {tmp} <<'EOF'
                {stdin_data}
                EOF
                        trap 'rm -f {tmp}' EXIT
                        {safe_cmd} < {tmp}
                        """
                ]
            else:
                full_cmd = cmd

            result = self.container.exec_run(
                cmd=full_cmd,
                workdir=final_workdir,
                demux=False
            )

            exit_code = result.exit_code
            output = result.output.decode("utf-8", errors="ignore")

            return exit_code, output

        except Exception as e:
            raise ContainerExecutionError(str(e))

    def stop(self, timeout: int = 10) -> None:
        """Dừng container"""
        if not self.container:
            self.logger.warning("Container not started")
            return

        try:
            self.logger.info(f"🛑 Stopping container: {self.container_name}")
            self.container.stop(timeout=timeout)

            if not self.auto_remove:
                self.container.remove()

            self.logger.info("✅ Container stopped and cleaned up")

        except Exception as e:
            self.logger.error(f"Error stopping container: {e}")
            try:
                self.container.remove(force=True)
                self.logger.info("✅ Force removed container")
            except Exception as force_err:
                self.logger.error(f"Cannot force remove: {force_err}")
        finally:
            self.container = None

    def __enter__(self):
        """Context manager support"""
        self.start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Auto cleanup"""
        self.stop()
        return False

