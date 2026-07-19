"""
Universal Logging System - Áp dụng cho toàn bộ project

Features:
- Console logging với colors
- File logging với rotation theo ngày
- Component-specific loggers
- Request ID tracking
- Performance monitoring
- Structured logging support
"""

import logging
import sys
import os
import json
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from pathlib import Path
from typing import Optional, Dict, Any
from datetime import datetime
from functools import wraps
import time
import traceback


class LoggerManager:
    """
    Quản lý logging cho toàn bộ application
    Singleton pattern - chỉ có 1 instance duy nhất
    """

    _instance = None
    _initialized = False
    _loggers = {}

    # ANSI color codes
    COLORS = {
        'DEBUG': '\033[36m',  # Cyan
        'INFO': '\033[32m',  # Green
        'WARNING': '\033[33m',  # Yellow
        'ERROR': '\033[31m',  # Red
        'CRITICAL': '\033[35m',  # Magenta
        'RESET': '\033[0m'  # Reset
    }

    # Emoji mapping
    EMOJIS = {
        'DEBUG': '🔍',
        'INFO': '✅',
        'WARNING': '⚠️',
        'ERROR': '❌',
        'CRITICAL': '🔥'
    }

    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super(LoggerManager, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        """Khởi tạo manager (chỉ chạy 1 lần)"""
        if not self._initialized:
            self.config = self._load_default_config()
            self._setup_log_directory()
            self._initialized = True

    def _load_default_config(self) -> Dict[str, Any]:
        """Load default configuration"""
        return {
            'log_dir': 'logs',
            'console_level': 'INFO',
            'file_level': 'DEBUG',
            'max_bytes': 10 * 1024 * 1024,  # 10MB
            'backup_count': 5,
            'enable_colors': True,
            'enable_emojis': True,
            'date_format': '%Y-%m-%d %H:%M:%S',
            'log_format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            'file_log_format': '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(funcName)s() - %(message)s',
        }

    def configure(self, config: Dict[str, Any]):
        """
        Cấu hình logging system

        Args:
            config: Dictionary chứa cấu hình
        """
        self.config.update(config)
        self._setup_log_directory()

        # Recreate all existing loggers with new config
        logger_names = list(self._loggers.keys())
        self._loggers.clear()
        for name in logger_names:
            self.get_logger(name)

    def _setup_log_directory(self):
        """Tạo thư mục logs"""
        self.log_dir = Path(self.config['log_dir'])
        self.log_dir.mkdir(exist_ok=True, parents=True)

        # Tạo subdirectories
        (self.log_dir / 'app').mkdir(exist_ok=True)
        (self.log_dir / 'error').mkdir(exist_ok=True)
        (self.log_dir / 'debug').mkdir(exist_ok=True)

    def get_logger(self, name: str, component: Optional[str] = None) -> logging.Logger:
        """
        Lấy logger cho module/class cụ thể

        Args:
            name: Tên logger (thường là __name__)
            component: Component category (optional)

        Returns:
            Logger instance

        Usage:
            logger = get_logger(__name__)
            logger = get_logger(__name__, component="API")
        """
        logger_key = f"{component}.{name}" if component else name

        if logger_key in self._loggers:
            return self._loggers[logger_key]

        # Create new logger
        logger = logging.getLogger(logger_key)
        logger.setLevel(logging.DEBUG)
        logger.propagate = False
        logger.handlers.clear()

        # Add handlers
        logger.addHandler(self._create_console_handler())
        logger.addHandler(self._create_file_handler(name))
        logger.addHandler(self._create_error_handler())

        # Cache logger
        self._loggers[logger_key] = logger

        return logger

    def _create_console_handler(self) -> logging.Handler:
        """Tạo console handler"""
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(getattr(logging, self.config['console_level'].upper()))

        if self.config['enable_colors']:
            formatter = ColoredFormatter(
                fmt=self.config['log_format'],
                datefmt=self.config['date_format'],
                enable_emojis=self.config['enable_emojis']
            )
        else:
            formatter = logging.Formatter(
                fmt=self.config['log_format'],
                datefmt=self.config['date_format']
            )

        handler.setFormatter(formatter)
        return handler

    def _create_file_handler(self, name: str) -> logging.Handler:
        """Tạo file handler cho tất cả logs"""
        log_file = self.log_dir / 'app' / f"{name}.log"

        handler = RotatingFileHandler(
            filename=log_file,
            maxBytes=self.config['max_bytes'],
            backupCount=self.config['backup_count'],
            encoding='utf-8'
        )
        handler.setLevel(getattr(logging, self.config['file_level'].upper()))

        formatter = logging.Formatter(
            fmt=self.config['file_log_format'],
            datefmt=self.config['date_format']
        )
        handler.setFormatter(formatter)

        return handler

    def _create_error_handler(self) -> logging.Handler:
        """Tạo error handler - chỉ log ERROR và CRITICAL"""
        log_file = self.log_dir / 'error' / 'errors.log'

        handler = TimedRotatingFileHandler(
            filename=log_file,
            when='midnight',
            interval=1,
            backupCount=30,  # Giữ 30 ngày
            encoding='utf-8'
        )
        handler.setLevel(logging.ERROR)

        formatter = logging.Formatter(
            fmt='%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(funcName)s() - %(message)s\n%(exc_info)s',
            datefmt=self.config['date_format']
        )
        handler.setFormatter(formatter)

        return handler

    def set_level(self, level: str):
        """Thay đổi log level cho tất cả loggers"""
        self.config['console_level'] = level
        for logger in self._loggers.values():
            for handler in logger.handlers:
                if isinstance(handler, logging.StreamHandler):
                    handler.setLevel(getattr(logging, level.upper()))


class ColoredFormatter(logging.Formatter):
    """Custom formatter với colors và emojis"""

    def __init__(self, *args, enable_emojis=True, **kwargs):
        super().__init__(*args, **kwargs)
        self.enable_emojis = enable_emojis

    def format(self, record):
        levelname = record.levelname

        # Add color
        if levelname in LoggerManager.COLORS:
            colored_levelname = (
                f"{LoggerManager.COLORS[levelname]}"
                f"{levelname}"
                f"{LoggerManager.COLORS['RESET']}"
            )

            # Add emoji
            if self.enable_emojis and levelname in LoggerManager.EMOJIS:
                colored_levelname = f"{LoggerManager.EMOJIS[levelname]} {colored_levelname}"

            record.levelname = colored_levelname

        result = super().format(record)
        record.levelname = levelname  # Reset

        return result


class StructuredLogger:
    """
    Logger hỗ trợ structured logging (JSON format)
    Dùng cho logging phức tạp với metadata
    """

    def __init__(self, logger: logging.Logger):
        self.logger = logger

    def log_structured(self, level: str, message: str, **kwargs):
        """
        Log với structured data

        Args:
            level: Log level (debug, info, warning, error, critical)
            message: Message
            **kwargs: Additional metadata
        """
        log_data = {
            'timestamp': datetime.now().isoformat(),
            'level': level.upper(),
            'message': message,
            'metadata': kwargs
        }

        log_method = getattr(self.logger, level.lower())
        log_method(json.dumps(log_data, ensure_ascii=False, indent=2))

    def debug(self, message: str, **kwargs):
        self.log_structured('debug', message, **kwargs)

    def info(self, message: str, **kwargs):
        self.log_structured('info', message, **kwargs)

    def warning(self, message: str, **kwargs):
        self.log_structured('warning', message, **kwargs)

    def error(self, message: str, **kwargs):
        self.log_structured('error', message, **kwargs)

    def critical(self, message: str, **kwargs):
        self.log_structured('critical', message, **kwargs)


# ============================================================================
# Decorators - Dùng để log functions/methods
# ============================================================================

def log_function_call(logger: Optional[logging.Logger] = None):
    """
    Decorator để tự động log function calls

    Usage:
        @log_function_call()
        def my_function(x, y):
            return x + y
    """

    def decorator(func):
        nonlocal logger
        if logger is None:
            logger = LoggerManager().get_logger(func.__module__)

        @wraps(func)
        def wrapper(*args, **kwargs):
            func_name = func.__name__
            logger.debug(f"🔵 Calling {func_name}() with args={args}, kwargs={kwargs}")

            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                elapsed = time.time() - start_time
                logger.debug(f"🟢 {func_name}() completed in {elapsed:.3f}s")
                return result
            except Exception as e:
                elapsed = time.time() - start_time
                logger.error(
                    f"🔴 {func_name}() failed after {elapsed:.3f}s: {e}\n"
                    f"{traceback.format_exc()}"
                )
                raise

        return wrapper

    return decorator


def log_execution_time(logger: Optional[logging.Logger] = None):
    """
    Decorator để log execution time

    Usage:
        @log_execution_time()
        def slow_function():
            time.sleep(2)
    """

    def decorator(func):
        nonlocal logger
        if logger is None:
            logger = LoggerManager().get_logger(func.__module__)

        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            elapsed = time.time() - start_time

            logger.info(f"⏱️ {func.__name__}() took {elapsed:.3f}s")
            return result

        return wrapper

    return decorator


def log_exceptions(logger: Optional[logging.Logger] = None, reraise=True):
    """
    Decorator để log exceptions

    Usage:
        @log_exceptions()
        def risky_function():
            raise ValueError("Something went wrong")
    """

    def decorator(func):
        nonlocal logger
        if logger is None:
            logger = LoggerManager().get_logger(func.__module__)

        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logger.exception(
                    f"❌ Exception in {func.__name__}(): {e}"
                )
                if reraise:
                    raise

        return wrapper

    return decorator


# ============================================================================
# Convenience functions
# ============================================================================

_manager = LoggerManager()


def configure_logging(config: Dict[str, Any]):
    """
    Cấu hình logging system

    Usage:
        configure_logging({
            'log_dir': 'logs',
            'console_level': 'DEBUG',
            'enable_colors': True
        })
    """
    _manager.configure(config)


def get_logger(name: str, component: Optional[str] = None) -> logging.Logger:
    """
    Lấy logger - function chính để sử dụng

    Usage:
        # In any module/class
        from core.logger import get_logger

        logger = get_logger(__name__)
        logger.info("Hello world")

        # With component
        logger = get_logger(__name__, component="API")
    """
    return _manager.get_logger(name, component)


def get_structured_logger(name: str) -> StructuredLogger:
    """
    Lấy structured logger

    Usage:
        logger = get_structured_logger(__name__)
        logger.info("User login", user_id=123, ip="1.2.3.4")
    """
    logger = _manager.get_logger(name)
    return StructuredLogger(logger)


def set_log_level(level: str):
    """
    Thay đổi log level globally

    Usage:
        set_log_level('DEBUG')
    """
    _manager.set_level(level)


# ============================================================================
# Testing
# ============================================================================

# if __name__ == "__main__":
#     print("=" * 60)
#     print("Testing Universal Logging System")
#     print("=" * 60)
#
#     # Configure
#     configure_logging({
#         'console_level': 'DEBUG',
#         'enable_colors': True,
#         'enable_emojis': True
#     })
#
#     # Test basic logging
#     logger1 = get_logger("TestModule1")
#     logger1.debug("This is debug message")
#     logger1.info("This is info message")
#     logger1.warning("This is warning message")
#     logger1.error("This is error message")
#     logger1.critical("This is critical message")
#
#     # Test with component
#     logger2 = get_logger("TestModule2", component="API")
#     logger2.info("API request received")
#
#     # Test structured logging
#     struct_logger = get_structured_logger("StructuredTest")
#     struct_logger.info(
#         "User action",
#         user_id=123,
#         action="login",
#         ip="192.168.1.1"
#     )
#
#
#     # Test decorators
#     @log_function_call()
#     def test_function(x, y):
#         return x + y
#
#
#     @log_execution_time()
#     def slow_function():
#         time.sleep(0.5)
#         return "done"
#
#
#     @log_exceptions()
#     def error_function():
#         raise ValueError("Test error")
#
#
#     test_function(10, 20)
#     slow_function()
#
#     try:
#         error_function()
#     except:
#         pass
#
#     print("\n✅ Check logs/ directory for log files")