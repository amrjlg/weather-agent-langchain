"""
配置管理模块 - 适配硅基流动
"""

import os
from typing import Final
from dotenv import load_dotenv

load_dotenv()

class Config:
    """应用配置类"""

    # API Keys
    OPENWEATHER_API_KEY: Final[str] = os.getenv('OPENWEATHER_API_KEY', '')
    SILICONFLOW_API_KEY: Final[str] = os.getenv('SILICONFLOW_API_KEY', '')
    SILICONFLOW_BASE_URL: Final[str] = os.getenv('SILICONFLOW_BASE_URL', 'https://api.siliconflow.cn/v1')

    # Model Configuration
    OPENAI_MODEL: Final[str] = os.getenv('OPENAI_MODEL', 'deepseek-llm-7b-chat')
    TEMPERATURE: Final[float] = float(os.getenv('TEMPERATURE', '0.3'))

    # Application Settings
    CACHE_TTL_MINUTES: Final[int] = int(os.getenv('CACHE_TTL_MINUTES', '10'))
    LOG_LEVEL: Final[str] = os.getenv('LOG_LEVEL', 'INFO')
    DEBUG: Final[bool] = os.getenv('DEBUG', 'False').lower() == 'true'

    # Weather API Settings
    WEATHER_BASE_URL: Final[str] = "http://api.openweathermap.org/data/2.5"
    WEATHER_UNITS: Final[str] = "metric"
    WEATHER_LANGUAGE: Final[str] = "zh_cn"


def validate_config() -> None:
    """
    验证必要的配置项
    """
    missing_vars = []

    if not Config.OPENWEATHER_API_KEY:
        missing_vars.append("OPENWEATHER_API_KEY")

    if not Config.SILICONFLOW_API_KEY:
        missing_vars.append("SILICONFLOW_API_KEY")

    if missing_vars:
        raise ValueError(f"缺少必要的环境变量: {', '.join(missing_vars)}")


def get_config_summary() -> dict:
    """获取配置摘要"""
    return {
        "ai_model": Config.OPENAI_MODEL,
        "weather_api_configured": bool(Config.OPENWEATHER_API_KEY),
        "siliconflow_configured": bool(Config.SILICONFLOW_API_KEY),
        "cache_ttl_minutes": Config.CACHE_TTL_MINUTES,
        "debug_mode": Config.DEBUG
    }