from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="multi-ai-provider",
    version="0.1.0",
    author="YQI AI",
    author_email="dev@yqiai.ai",
    description="A lightweight Python library for unified multi-AI provider management",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yqiai/multi-ai-provider",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries",
    ],
    python_requires=">=3.8",
    install_requires=[
        "anthropic>=0.28",
        "openai>=1.0",
        "requests>=2.28",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "black>=22.0",
            "flake8>=4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "multi-ai-provider=multi_ai_provider.cli:main",
        ],
    },
)
