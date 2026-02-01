# Installation Guide

This guide will walk you through the process of installing the Educational Content Assistant on your system.

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 500MB for the application and dependencies

### Recommended Requirements
- **Python**: 3.10 or higher
- **RAM**: 16GB
- **Storage**: 2GB for the application, models, and cache

## Prerequisites

Before installing, ensure you have the following installed:

### 1. Python

Check if Python is installed:
```bash
python --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

### 2. pip

pip usually comes with Python. Verify:
```bash
pip --version
```

### 3. Git

Check Git installation:
```bash
git --version
```

Download from [git-scm.com](https://git-scm.com/) if needed.

## Installation Methods

### Method 1: Clone from GitHub (Recommended)

1. **Clone the repository**
```bash
git clone https://github.com/Adithyan-Suresh-05/educational-content-assistant.git
cd educational-content-assistant
```

2. **Create a virtual environment** (recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```

Edit the `.env` file with your configuration (API keys, settings, etc.)

5. **Verify installation**
```bash
python -m educational_assistant --version
```

### Method 2: Install from PyPI (Future)

Once published to PyPI:
```bash
pip install educational-content-assistant
```

### Method 3: Development Installation

For contributors and developers:

1. **Clone and enter directory**
```bash
git clone https://github.com/Adithyan-Suresh-05/educational-content-assistant.git
cd educational-content-assistant
```

2. **Install in editable mode with development dependencies**
```bash
pip install -e ".[dev]"
```

3. **Install pre-commit hooks**
```bash
pre-commit install
```

## Post-Installation Setup

### 1. Configuration

Create and configure your `.env` file:

```env
# API Keys (if using AI services)
OPENAI_API_KEY=your_api_key_here
ANTHROPIC_API_KEY=your_api_key_here

# Application Settings
APP_ENV=development
LOG_LEVEL=INFO
CACHE_DIR=./cache

# Database (if applicable)
DATABASE_URL=sqlite:///./educational_assistant.db
```

### 2. Initialize Database (if applicable)

```bash
python scripts/init_db.py
```

### 3. Download Required Models (if applicable)

```bash
python scripts/download_models.py
```

## Verification

Run the test suite to ensure everything is working:

```bash
pytest tests/
```

Try a simple command:
```bash
python main.py generate --type lesson --subject "Math" --topic "Addition"
```

## Updating

To update to the latest version:

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Troubleshooting

### Common Issues

**Issue: `ModuleNotFoundError`**
- Solution: Ensure virtual environment is activated and dependencies are installed
```bash
pip install -r requirements.txt
```

**Issue: Permission denied**
- Solution: Use `sudo` on Linux/macOS or run as Administrator on Windows
- Or install in user space: `pip install --user -r requirements.txt`

**Issue: Python version incompatibility**
- Solution: Use Python 3.8 or higher
```bash
python --version  # Check version
```

**Issue: SSL Certificate errors**
- Solution: Update pip and certificates
```bash
pip install --upgrade pip certifi
```

### Getting Help

If you encounter issues:
1. Check the [Troubleshooting Guide](../troubleshooting.md)
2. Search [existing issues](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues)
3. Open a [new issue](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues/new) with details

## Next Steps

- Read the [Quick Start Guide](quickstart.md)
- Explore [Configuration Options](configuration.md)
- Check out [Usage Examples](../examples/)
- Join the [Community Discussions](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)

---

[← Back to Documentation Index](../index.md)
