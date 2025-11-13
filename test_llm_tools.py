from typing import Type

from config import Config
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import BaseTool
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

from src.chains.response_chain import ResponseFormatter
from src.tools.location_tool import LocationParser
from src.tools.weather_tool import WeatherAPI


# 1. 定义本地 Agent 的工具类
class LocalAgentInput(BaseModel):
    query: str = Field(description="要发送给本地agent的查询内容")


class WeatherTool(BaseTool):
    name = "weather-agent-langchain"
    description = "调用本地agent来查询天气"
    args_schema: Type[BaseModel] = LocalAgentInput

    weather_api = WeatherAPI()
    responseFormatter =ResponseFormatter()

    def _run(self, query: str) -> str:
        """调用本地agent的HTTP接口"""
        try:
            formatted_data = self.weather_api.get_current_weather(query)
            return self.responseFormatter.format_weather_response(formatted_data)
        except Exception as e:
            return f"调用本地agent时出错: {str(e)}"


# 2. 初始化 LLM 和工具
llm = ChatOpenAI(
    openai_api_base=Config.WEATHER_BASE_URL,
    openai_api_key=Config.OPENWEATHER_API_KEY,
    model=Config.OPENAI_MODEL,  # 使用正确的模型名称
    temperature=0.7,
)

location_parser = LocationParser(llm)

# 创建工具列表
tools = [WeatherTool()]

# 3. 创建 Agent 提示模板
prompt = ChatPromptTemplate.from_messages([
    ("system", """你是一个智能助手，可以调用本地agent来查询天气。
    你需要
    请用中文回复。"""),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# 4. 创建 Agent
# agent = create_tool_calling_agent(llm, tools, prompt)
agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)


# 5. 使用 Agent
def ask_question(question: str):
    location = location_parser.parse_location(question)
    print(location)
    result = agent_executor.invoke({"input": location})
    return result["output"]


# 测试
if __name__ == "__main__":
    response = ask_question("帮我查询一下广州的天气")
    print(response)