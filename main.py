#!/usr/bin/env python3
"""
智能天气查询Agent主程序 - Python 3.10 优化版本
基于LangChain构建，支持自然语言天气查询
"""

import os
import sys
from typing import NoReturn
from colorama import init, Fore, Style

# 添加src目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.weather_agent import WeatherAgent
from config import validate_config, get_config_summary, Config

# 初始化colorama（用于彩色输出）
init(autoreset=True)


def print_banner() -> None:
    """打印应用横幅"""
    banner = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║             智能天气查询Agent (Python 3.10 + LangChain)          ║
║                                                                  ║
║         🌤️  实时天气查询 | 🗣️ 自然语言理解 | 💬 对话记忆        ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(banner)


def print_help() -> None:
    """打印帮助信息"""
    help_text = f"""
{Fore.YELLOW}使用说明:{Style.RESET_ALL}
- 输入城市名称查询天气 (例如: "北京天气怎么样?")
- 输入"帮助"查看此信息
- 输入"退出"或"quit"结束程序
- 支持上下文记忆，可以连续对话

{Fore.GREEN}示例查询:{Style.RESET_ALL}
- "今天北京天气如何？"
- "上海和北京的天气对比"
- "明天广州会下雨吗？"
- "最近三天深圳的天气"
- "纽约的温度是多少？"
"""
    print(help_text)


def print_debug_info() -> None:
    """打印调试信息"""
    if Config.DEBUG:
        config_summary = get_config_summary()
        print(f"{Fore.MAGENTA}[DEBUG] 配置摘要: {config_summary}{Style.RESET_ALL}")


def main() -> NoReturn:
    """主程序入口"""
    try:
        # 验证配置
        print(f"{Fore.YELLOW}正在验证配置...{Style.RESET_ALL}")
        validate_config()
        print(f"{Fore.GREEN}✓ 配置验证成功{Style.RESET_ALL}")

        # 初始化Agent
        print(f"{Fore.YELLOW}正在初始化天气Agent...{Style.RESET_ALL}")
        agent = WeatherAgent()
        print(f"{Fore.GREEN}✓ Agent初始化完成{Style.RESET_ALL}")

        # 显示横幅和帮助
        print_banner()
        print_help()
        print_debug_info()

        # 对话循环
        print(f"{Fore.CYAN}开始对话吧！{Style.RESET_ALL}\n")

        while True:
            try:
                user_input = input(f"{Fore.BLUE}您: {Style.RESET_ALL}").strip()

                if not user_input:
                    continue

                # 处理退出命令
                if user_input.lower() in ['退出', 'quit', 'exit', 'q']:
                    print(f"{Fore.YELLOW}再见！感谢使用智能天气查询Agent。{Style.RESET_ALL}")
                    sys.exit(0)

                # 处理帮助命令
                if user_input.lower() in ['帮助', 'help']:
                    print_help()
                    continue

                # 处理调试命令
                if user_input.lower() == 'debug':
                    print_debug_info()
                    continue

                # 处理天气查询
                print(f"{Fore.YELLOW}思考中...{Style.RESET_ALL}")
                response = agent.query(user_input)
                print(f"{Fore.GREEN}助手: {response}{Style.RESET_ALL}")

            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}再见！感谢使用智能天气查询Agent。{Style.RESET_ALL}")
                sys.exit(0)
            except Exception as e:
                print(f"{Fore.RED}错误: {str(e)}{Style.RESET_ALL}")

    except ValueError as e:
        print(f"{Fore.RED}配置错误: {str(e)}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}请检查.env文件中的API密钥配置{Style.RESET_ALL}")
        sys.exit(1)
    except Exception as e:
        print(f"{Fore.RED}启动失败: {str(e)}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == "__main__":
    main()