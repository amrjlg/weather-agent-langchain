"""
对话记忆管理 - 修复导入问题
"""

from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
from src.utils.logger import get_logger


class EnhancedMemory:
    """增强的记忆管理器"""

    def __init__(self, llm: ChatOpenAI) -> None:
        """
        初始化增强记忆

        Args:
            llm: 语言模型实例
        """
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            input_key="input",
            output_key="output"
        )
        self.llm = llm
        self.logger = get_logger(__name__)
        self.logger.info("EnhancedMemory初始化完成")

    def save_context(self, user_input: str, agent_response: str) -> None:
        """
        保存对话上下文

        Args:
            user_input: 用户输入
            agent_response: Agent回复
        """
        try:
            self.memory.save_context(
                {"input": user_input},
                {"output": agent_response}
            )
            self.logger.info("对话上下文已保存")
        except Exception as e:
            self.logger.error(f"保存对话上下文时出错: {str(e)}")

    def clear_memory(self) -> None:
        """清空记忆"""
        self.memory.clear()
        self.logger.info("对话记忆已清空")

    @property
    def chat_history(self) -> list:
        """获取对话历史"""
        return self.memory.chat_memory.messages

    def get_conversation_summary(self) -> str:
        """
        获取对话摘要（扩展功能）

        Returns:
            对话摘要
        """
        # 简化实现
        messages = self.chat_history
        return f"对话包含 {len(messages)} 条消息"