"""
天气API工具 - 兼容最新版本
"""

import requests
from datetime import datetime, timedelta
from typing import Any
from config import Config
from src.utils.logger import get_logger


class WeatherAPI:
    """天气API客户端"""

    def __init__(self) -> None:
        """初始化WeatherAPI"""
        self.api_key = Config.OPENWEATHER_API_KEY
        self.base_url = Config.WEATHER_BASE_URL
        self.cache = {}
        self.cache_ttl = timedelta(minutes=Config.CACHE_TTL_MINUTES)
        self.logger = get_logger(__name__)
        self.logger.info("WeatherAPI初始化完成")

    def get_current_weather(self, city: str) -> dict:
        """
        获取当前天气信息

        Args:
            city: 城市名称

        Returns:
            天气数据字典或错误信息
        """
        cache_key = f"current_{city}"

        # 检查缓存
        if self._check_cache(cache_key):
            self.logger.info(f"从缓存获取天气数据: {city}")
            return self.cache[cache_key][1]

        self.logger.info(f"从API获取天气数据: {city}")

        url = f"{self.base_url}/weather"
        params = {
            'q': city,
            'appid': self.api_key,
            'units': Config.WEATHER_UNITS,
            'lang': Config.WEATHER_LANGUAGE
        }

        try:
            response = requests.get(url, params=params, timeout=10)

            # 更详细的错误处理
            if response.status_code == 401:
                return {'error': 'API密钥无效，请检查OPENWEATHER_API_KEY配置'}
            elif response.status_code == 404:
                return {'error': f'找不到城市: {city}'}
            elif response.status_code == 429:
                return {'error': 'API调用次数超限，请稍后重试'}
            elif response.status_code != 200:
                return {'error': f'API请求失败，状态码: {response.status_code}'}

            data = response.json()

            # 格式化响应数据
            formatted_data = self._format_weather_data(data)

            # 更新缓存
            self.cache[cache_key] = (datetime.now(), formatted_data)

            return formatted_data

        except requests.exceptions.Timeout:
            error_msg = "API请求超时，请检查网络连接"
            self.logger.error(error_msg)
            return {'error': error_msg}
        except requests.exceptions.ConnectionError:
            error_msg = "网络连接错误，请检查网络设置"
            self.logger.error(error_msg)
            return {'error': error_msg}
        except requests.exceptions.RequestException as e:
            error_msg = f"API请求失败: {str(e)}"
            self.logger.error(error_msg)
            return {'error': error_msg}
        except Exception as e:
            error_msg = f"处理天气数据时出错: {str(e)}"
            self.logger.error(error_msg)
            return {'error': error_msg}

    def _format_weather_data(self, data: dict) -> dict:
        """
        格式化天气数据
        """
        return {
            'location': data.get('name', '未知'),
            'temperature': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'humidity': data['main']['humidity'],
            'pressure': data['main'].get('pressure'),
            'description': data['weather'][0]['description'],
            'wind_speed': data['wind']['speed'],
            'wind_direction': data['wind'].get('deg'),
            'visibility': data.get('visibility'),
            'cloudiness': data['clouds'].get('all'),
            'timestamp': datetime.now().isoformat()
        }

    def _check_cache(self, cache_key: str) -> bool:
        """
        检查缓存是否有效
        """
        if cache_key in self.cache:
            cached_time, data = self.cache[cache_key]
            if datetime.now() - cached_time < self.cache_ttl:
                return True
            else:
                # 清理过期缓存
                del self.cache[cache_key]
        return False

    def clear_cache(self) -> None:
        """清空缓存"""
        self.cache.clear()
        self.logger.info("天气缓存已清空")