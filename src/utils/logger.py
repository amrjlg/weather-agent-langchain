"""
日志工具 - Python 3.10 优化版本
"""

import logging
import sys
from typing import Final
from config import Config


def get_logger(name: str) -> logging.Logger:
    """
    获取日志记录器

    Args:
        name: 日志记录器名称

    Returns:
        配置好的日志记录器
    """
    logger = logging.getLogger(name)

    if not logger.handlers:
        # Python 3.10 的匹配语句
        match Config.LOG_LEVEL.upper():
            case "DEBUG":
                level = logging.DEBUG
            case "INFO":
                level = logging.INFO
            case "WARNING":
                level = logging.WARNING
            case "ERROR":
                level = logging.ERROR
            case "CRITICAL":
                level = logging.CRITICAL
            case _:
                level = logging.INFO

        logger.setLevel(level)

        # 创建控制台处理器
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(level)

        # 创建格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)

        # 添加处理器到日志记录器
        logger.addHandler(handler)

        # 防止日志传播到根日志记录器
        logger.propagate = False

    return logger


# 预定义的日志记录器
MAIN_LOGGER: Final[logging.Logger] = get_logger("main")
AGENT_LOGGER: Final[logging.Logger] = get_logger("agent")
TOOL_LOGGER: Final[logging.Logger] = get_logger("tools")