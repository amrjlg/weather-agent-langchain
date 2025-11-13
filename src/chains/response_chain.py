"""
响应处理链 - Python 3.10 优化版本
为未来扩展预留
"""

from typing import Any

from langchain.chains import LLMChain


class ResponseFormatter:
    """响应格式化器"""

    @staticmethod
    def format_weather_response(weather_data: dict[str, Any]) -> str:
        """
        格式化天气响应

        Args:
            weather_data: 天气数据

        Returns:
            格式化的响应文本
        """
        # 使用 Python 3.10 的匹配语句
        match weather_data:
            case {'error': error_msg}:
                return f"抱歉，获取天气信息时出现错误: {error_msg}"
            case _:
                return (
                    f"{weather_data['location']}的天气:\n"
                    f"🌡️ 温度: {weather_data['temperature']}°C\n"
                    f"🤔 体感: {weather_data['feels_like']}°C\n"
                    f"💧 湿度: {weather_data['humidity']}%\n"
                    f"🌤️ 天气: {weather_data['description']}\n"
                    f"💨 风速: {weather_data['wind_speed']} m/s"
                )