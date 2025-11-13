"""
使用工具调用架构的天气Agent - 更稳定可靠
"""

import os
from typing import Dict, Any
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain_core.prompts import ChatPromptTemplate

from config import Config
from src.tools.location_tool import LocationParser
from src.tools.weather_tool import WeatherAPI
from src.utils.logger import get_logger


class WeatherAgent:
    """使用工具调用架构的天气Agent"""

    def __init__(self) -> None:
        """初始化工具调用Agent"""
        self.logger = get_logger(__name__)
        self.logger.info("初始化工具调用WeatherAgent...")

        # 初始化LLM
        self.llm = ChatOpenAI(
            model=Config.OPENAI_MODEL,
            temperature=0.1,
            api_key=Config.SILICONFLOW_API_KEY,
            base_url=Config.SILICONFLOW_BASE_URL
        )

        self.location_parser = LocationParser(self.llm)
        # 初始化工具
        self.tools = self._setup_tools()

        # 创建提示词
        self.prompt = self._create_prompt()

        # 创建Agent
        self.agent = create_tool_calling_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt
        )

        # 创建执行器
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=3
        )

        self.logger.info("工具调用WeatherAgent初始化完成")

    def _setup_tools(self) -> list:
        """设置工具"""
        weather_api = WeatherAPI()

        tools = [
            Tool(
                name="get_weather",
                description="获取指定城市的天气信息",
                func=lambda city: self._get_weather_wrapper(city, weather_api),
                args_schema=None
            ),
            Tool(
                name="parse_location",
                func=self.location_parser.parse_location,
                description="从用户输入中提取地理位置信息"
            )
        ]
        return tools

    def _get_weather_wrapper(self, city: str, weather_api: WeatherAPI) -> str:
        """包装天气查询函数"""
        try:
            weather_data = weather_api.get_current_weather(city)

            if 'error' in weather_data:
                return f"错误: {weather_data['error']}"
            else:
                return (
                    f"城市: {weather_data['location']}, "
                    f"温度: {weather_data['temperature']}°C, "
                    f"体感温度: {weather_data['feels_like']}°C, "
                    f"湿度: {weather_data['humidity']}%, "
                    f"天气: {weather_data['description']}, "
                    f"风速: {weather_data['wind_speed']}m/s"
                )
        except Exception as e:
            return f"查询失败: {str(e)}"

    def _create_prompt(self) -> ChatPromptTemplate:
        """创建提示词"""
        return ChatPromptTemplate.from_messages([
            ("system", """你是一个天气助手。当用户没有给出位置信息时，友好的提示用户需要指定位置，
            当用户询问天气时，你需要先使用parse_location工具解析地址，如果解析的结果是未知，则直接响应用户位置信息解析失败。
            然后再使用get_weather工具解析到的地址的天气信息。请用友好、专业的中文回复用户，包含完整的天气信息。"""),
            ("placeholder", "{chat_history}"),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ])

    def query(self, user_input: str) -> str:
        """处理用户查询"""
        try:
            self.logger.info(f"处理查询: {user_input}")

            response = self.agent_executor.invoke({
                "input": user_input
            })

            self.logger.info("查询完成")
            return response["output"]

        except Exception as e:
            error_msg = f"请求失败: {str(e)}"
            self.logger.error(error_msg)
            return "抱歉，暂时无法处理您的请求。"