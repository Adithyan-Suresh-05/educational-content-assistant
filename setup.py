from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="educational-content-assistant",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="An AI-powered assistant for generating educational content with smart lesson adaptation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Adithyan-Suresh-05/educational-content-assistant",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Education",
        "Topic :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "pyyaml>=6.0",
        "python-dotenv>=0.19.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ],
        "openai": ["openai>=1.0.0"],
        "anthropic": ["anthropic>=0.3.0"],
        "export": [
            "reportlab>=3.6.0",
            "python-docx>=0.8.11",
            "markdown>=3.4.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "edu-assistant=main:cli",
        ],
    },
)
