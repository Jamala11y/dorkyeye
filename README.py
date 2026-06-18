#!/usr/bin/env python3
"""
DorkEye - Open Source Intelligence (OSINT) Framework

A Python-based OSINT framework for automated Google Dorking and advanced 
security analysis.
"""

def display_readme():
    """Display the DorkEye README"""
    
    readme_content = """
# DorkEye - Open Source Intelligence (OSINT) Framework

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Status: Active Development](https://img.shields.io/badge/Status-Active%20Development-brightgreen)]()

> **DorkEye** is a Python-based Open Source Intelligence (OSINT) framework 
> that automates the discovery and analysis of publicly accessible sensitive 
> information through intelligent search queries, API integrations, and security 
> vulnerability scanning.

## Features

### Core Capabilities
- **Interactive Wizard**: Guided configuration setup for all settings
- **Advanced Dork Generator**: Build and customize search queries for multiple engines
- **Multi-Agent Analysis Pipeline**: Parallel vulnerability detection
- **Security Scanning**: SQL Injection, XSS, CSRF, Path Traversal detection
- **Secrets Detection**: Exposed credentials and API keys
- **HTML Report Export**: Beautiful, interactive reports with filtering

### Integrations
- **Shodan**: Internet-connected device discovery
- **Censys**: Certificate and service enumeration
- **ZoomEye**: Network asset identification
- **FOFA**: Cyberspace mapping platform
- **DorkGenius**: AI-powered dork generation
- **DorkGPT**: GPT-based query generation
- **GHDB**: Google Hacking Database access
- **SearchDorks**: Multi-engine dork generation

## Requirements

- Python 3.8 or higher
- pip or conda

## Installation

### Clone the Repository
```bash
git clone https://github.com/dorkeye/dorkeye.git
cd DorkEye
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Install from Source
```bash
pip install -e .
```

## Quick Start

### 1. Run Configuration Wizard
```bash
python -m dorkeye.main --wizard
```

### 2. Generate Dorks
```bash
python -m dorkeye.main --generate "sql injection vulnerability"
```

### 3. View Configuration
```bash
python -m dorkeye.main --show-config
```

## Usage Examples

### Python API Usage

```python
from dorkeye import DorkEye

# Initialize DorkEye
dorkeye = DorkEye()

# Run setup wizard
dorkeye.run_wizard()

# Generate custom dorks
dorks = dorkeye.generate_dorks(
    keywords=["admin", "config"],
    filetype="php",
    site="example.com"
)

# Analyze content
analysis = dorkeye.analyze_content(
    content="<html>...</html>",
    url="https://example.com"
)

# Generate report
report_path = dorkeye.generate_report(
    title="Security Assessment Report",
    data=analysis,
    format="html",
    filters={"severity": "CRITICAL"}
)
```

## Project Structure

```
DorkEye/
├── src/
│   └── dorkeye/
│       ├── __init__.py
│       ├── main.py
│       ├── wizard.py
│       ├── dork_generator.py
│       ├── analyzer.py
│       ├── scanner.py
│       ├── report_generator.py
│       ├── api_integrations.py
│       ├── config_manager.py
│       └── logger.py
├── tests/
├── docs/
├── config/
├── requirements.txt
├── setup.py
└── README.md
```

## Security

### Important Guidelines

1. **Responsible Disclosure**: Only use DorkEye on authorized systems
2. **API Keys**: Store securely in `.env` files, never commit to version control
3. **Rate Limiting**: Respect API rate limits and service terms
4. **Legal Compliance**: Ensure compliance with local laws and regulations

### Configuration Security

Sensitive API keys are stored in `config/dorkeye_config.json`. Secure this file:

```bash
chmod 600 config/dorkeye_config.json
```

## Configuration File

Default configuration structure in `config/dorkeye_config.json`:

```json
{
  "search_engines": {
    "google": {"enabled": true, "timeout": 10, "max_results": 100},
    "bing": {"enabled": true, "timeout": 10, "max_results": 100},
    "duckduckgo": {"enabled": true, "timeout": 10, "max_results": 100}
  },
  "api_keys": {
    "shodan": "",
    "censys": "",
    "zoomeye": "",
    "fofa": ""
  },
  "security_scanning": {
    "sqli_detection": true,
    "xss_detection": true,
    "csrf_detection": true,
    "secrets_scanning": true
  },
  "output": {
    "format": "html",
    "save_path": "reports/"
  }
}
```

## Testing

Run unit tests:

```bash
pytest tests/
```

With coverage:

```bash
pytest --cov=src/dorkeye tests/
```

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
- GitHub Issues: Report bugs
- Documentation: Wiki
- Email: support@dorkeye.com

## Disclaimer

This tool is designed for authorized security testing and OSINT research only. 
Users are responsible for ensuring their use complies with all applicable laws 
and regulations. Unauthorized access to computer systems is illegal.

---

**DorkEye v1.0** - Making OSINT reconnaissance intelligent and automated
"""
    
    print(readme_content)


if __name__ == "__main__":
    display_readme()
    input("\nPress Enter to exit...")
