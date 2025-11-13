# 智能天气查询Agent (基于LangChain + Python 3.10)

这是一个基于LangChain和Python 3.10的智能天气查询Agent，能够理解自然语言查询并提供准确的天气信息。

## 环境要求

- **Python**: 3.10.x (严格要求)
- 需要 OpenWeatherMap 和 OpenAI 的 API 密钥

## 功能特性

- 🌤️ 实时天气查询
- 🗣️ 自然语言理解
- 💬 对话记忆功能
- 🧠 智能位置解析
- 🔄 数据缓存机制
- 🎨 彩色控制台输出

## 快速开始

1. 确保已安装 Python 3.10

```bash
python --version
```

## 项目结构

- `src/agents/` - Agent核心逻辑

- `src/tools/` - 工具函数（天气API、位置解析等）

- `src/memory/` - 对话记忆管理

- `src/chains/` - 处理链

- `src/utils/` - 工具函数

