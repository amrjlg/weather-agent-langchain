#!/usr/bin/env python3
"""
测试工具功能
"""

import os
import sys

# 添加src目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.tools.weather_tool import WeatherAPI
from src.tools.location_tool import LocationParser
from config import Config, validate_config
from langchain_openai import ChatOpenAI


def test_weather_tool():
    """测试天气工具"""
    print("测试天气工具...")

    try:
        weather_api = WeatherAPI()

        # 测试几个城市
        test_cities = ["北京", "上海", "广州"]

        for city in test_cities:
            print(f"\n测试城市: {city}")
            result = weather_api.get_current_weather(city)
            if 'error' in result:
                print(f"❌ {city}: {result['error']}")
            else:
                print(f"✅ {city}: 温度 {result['temperature']}°C, {result['description']}")

        return True
    except Exception as e:
        print(f"❌ 天气工具测试失败: {e}")
        return False


def test_location_parser():
    """测试位置解析工具"""
    print("\n测试位置解析工具...")

    try:
        llm = ChatOpenAI(
            model=Config.OPENAI_MODEL,
            temperature=Config.TEMPERATURE,
            api_key=Config.SILICONFLOW_API_KEY,
            base_url=Config.SILICONFLOW_BASE_URL
        )

        location_parser = LocationParser(llm)

        test_inputs = [
            "北京天气怎么样",
            "今天上海的天气",
            "帮我查一下广州的温度",
            "明天纽约的天气如何"
        ]

        for text in test_inputs:
            location = location_parser.parse_location(text)
            print(f"输入: '{text}' -> 解析位置: '{location}'")

        return True
    except Exception as e:
        print(f"❌ 位置解析工具测试失败: {e}")
        return False


def main():
    print("=" * 50)
    print("工具功能测试")
    print("=" * 50)

    try:
        validate_config()
        print("✅ 配置验证成功")
    except Exception as e:
        print(f"❌ 配置验证失败: {e}")
        return

    weather_ok = test_weather_tool()
    location_ok = test_location_parser()

    print("\n" + "=" * 50)
    if weather_ok and location_ok:
        print("🎉 所有工具测试通过！")
    else:
        print("❌ 有些工具测试失败")


if __name__ == "__main__":
    main()