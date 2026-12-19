from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="multi-ai-provider",
    version="0.1.0",
    author="Xiangfan Xu",
    author_email="1102216761@qq.com",
    description="A unified library for managing multiple AI providers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/xiangfanxu/multi-ai-provider",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    keywords="ai, anthropic, claude, openai, gpt, api, integration",
    project_urls={
        "Bug Tracker": "https://github.com/xiangfanxu/multi-ai-provider/issues",
        "Documentation": "https://github.com/xiangfanxu/multi-ai-provider#readme",
        "Source Code": "https://github.com/xiangfanxu/multi-ai-provider",
    },
)
