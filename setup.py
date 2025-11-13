"""
项目安装配置 - 支持Python 3.10
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="weather-agent-langchain",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A smart weather query agent based on LangChain and Python 3.10",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/amrjlg/weather-agent-langchain",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3.10",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires="==3.10.*",
    install_requires=[
        "langchain>0.1.17",
        "langchain-community>=0.0.36",
        "langchain-openai>=0.0.8",
        "openai>=1.30.1",
        "requests>=2.31.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.4.2",
        "colorama>=0.4.6",
    ],
    extras_require={
        "web": ["fastapi>=0.104.1", "uvicorn>=0.24.0"],
        "dev": ["pytest>=7.0.0", "black>=22.0.0", "mypy>=1.0.0"],
    },
    entry_points={
        "console_scripts": [
            "weather-agent=main:main",
        ],
    },
)