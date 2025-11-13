"""
位置解析工具 - 修复导入问题
"""

from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI
from src.utils.logger import get_logger


class LocationParser:
    """位置解析器"""

    def __init__(self, llm: ChatOpenAI) -> None:
        """
        初始化位置解析器

        Args:
            llm: 语言模型实例
        """
        self.llm = llm
        self.logger = get_logger(__name__)
        self.prompt = PromptTemplate(
            input_variables=["user_input"],
            template="""你是一个专业的城市名称转换器。请严格按照以下规则转换：

转换规则：
1. 将中文城市名转换为标准英文名
2. 格式：英文城市名,国家代码（中国城市使用CN）
3. 只返回转换后的结果，不要任何额外文字

示例：
北京 -> Beijing,CN
上海 -> Shanghai,CN  
重庆 -> Chongqing,CN
纽约 -> New York,US
伦敦 -> London,GB

现在请转换：{user_input}
只返回转换结果："""
        )
        # 使用新的 RunnableSequence 替代 LLMChain
        self.chain = self.prompt | self.llm
        self.logger.info("LocationParser初始化完成")

    def parse_location(self, user_input: str) -> str:
        """
        从用户输入中解析位置信息

        Args:
            user_input: 用户输入文本

        Returns:
            解析出的位置名称或"未知"
        """
        try:
            self.logger.info(f"解析位置信息: {user_input}")
            response = self.chain.invoke({"user_input": user_input})
            self.logger.info(f"位置解析响应: {response}")
            # 新的 API 返回的是 AIMessage 对象，需要提取 content
            location = response.content.strip() if hasattr(response, 'content') else str(response).strip()

            if location == "未知" or not location:
                return "未知"

            self.logger.info(f"解析到的位置: {location}")
            return location

        except Exception as e:
            self.logger.error(f"位置解析错误: {str(e)}")
            return "未知"