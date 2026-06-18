# DorkEye - Open Source Intelligence (OSINT) Framework

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Status: Active Development](https://img.shields.io/badge/Status-Active%20Development-brightgreen)]()

> **DorkEye** is a Python-based Open Source Intelligence (OSINT) framework that automates the discovery and analysis of publicly accessible sensitive information through intelligent search queries, API integrations, and security vulnerability scanning.

## 🎯 Features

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

## 📋 Requirements

- Python 3.8 or higher
- pip or conda

## 🚀 Installation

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

## 🔧 Quick Start

### 1. Run Configuration Wizard
```bash
python -m dorkeye.main --wizard
```

This interactive wizard will guide you through:
- API key configuration
- Search engine setup
- Security scanning preferences
- Output format selection

### 2. Generate Dorks
```bash
python -m dorkeye.main --generate "sql injection vulnerability"
```

### 3. View Configuration
```bash
python -m dorkeye.main --show-config
```

## 📖 Usage Examples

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

## 🔍 Dork Generator

The dork generator creates optimized search queries for:

- **SQL Injection Discovery**: Find vulnerable parameters
- **Configuration Files**: Locate exposed configs (.env, wp-config.php)
- **Backup Files**: Discover backup and archive files
- **Credentials**: Find exposed password lists
- **Advanced Queries**: Custom multi-filter searches

```python
from dorkeye import DorkGenerator

gen = DorkGenerator()

# SQL injection detection dork
sqli_dork = gen.generate_sqli_dork("example.com")

# Configuration file discovery
config_dork = gen.generate_config_dork("example.com")

# Advanced dork with multiple filters
advanced = gen.generate_advanced_dork(
    keywords=["admin", "database"],
    filters={
        "site": "example.com",
        "filetype": "sql"
    }
)
```

## 🛡️ Security Scanner

Detect multiple vulnerability types:

```python
from dorkeye import SecurityScanner

scanner = SecurityScanner()

# Scan for all vulnerabilities
findings = scanner.scan_all(
    content=html_content,
    url="https://example.com"
)

# Specific scans
sqli_findings = scanner.scan_sqli(content, url)
xss_findings = scanner.scan_xss(content, url)
credentials = scanner.scan_credentials(content, url)
```

## 📊 Report Generation

Generate professional reports in multiple formats:

```python
from dorkeye import ReportGenerator

report_gen = ReportGenerator()

# HTML report with filtering
html_report = report_gen.generate_html_report(
    title="Assessment Report",
    data=analysis_data,
    filters={"severity": "CRITICAL"}
)

# JSON report
json_report = report_gen.generate_json_report(
    title="Assessment Report",
    data=analysis_data
)
```

## 📁 Project Structure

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

## 🔐 Security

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

## 📝 Configuration File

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

## 🧪 Testing

Run unit tests:

```bash
pytest tests/
```

With coverage:

```bash
pytest --cov=src/dorkeye tests/
```

## 📚 Advanced Features

### Custom Agents

Create custom analysis agents:

```python
from dorkeye.analyzer import Agent, MultiAgentAnalyzer

class CustomAgent(Agent):
    def analyze(self, data):
        # Custom analysis logic
        return {"custom": "result"}

analyzer = MultiAgentAnalyzer()
analyzer.add_agent(CustomAgent())
```

### API Integration

Use integrated APIs:

```python
from dorkeye.api_integrations import APIManager

api_manager = APIManager({
    "shodan": "your-api-key",
    "censys": "your-api-key"
})

# Search Shodan
results = api_manager.search("shodan", "wordpress admin")

# Search Censys
censys = api_manager.get_api("censys")
results = censys.search("nginx")
```

## 🐛 Troubleshooting

### API Connection Issues
- Verify API keys are correct
- Check internet connection
- Review API rate limits
- Check firewall/proxy settings

### Report Generation Issues
- Ensure output directory exists and is writable
- Check disk space
- Verify file permissions

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Commit changes with clear messages
4. Push to the branch
5. Submit a Pull Request

## 📞 Support

For issues and questions:
- GitHub Issues: [Report bugs](https://github.com/dorkeye/dorkeye/issues)
- Documentation: [Wiki](https://github.com/dorkeye/dorkeye/wiki)

## ⚠️ Disclaimer

This tool is designed for authorized security testing and OSINT research only. Users are responsible for ensuring their use complies with all applicable laws and regulations. Unauthorized access to computer systems is illegal.

## 🙏 Acknowledgments

- OWASP for security standards
- Exploit-DB for GHDB
- Open source community

---

**DorkEye v1.0** - Making OSINT reconnaissance intelligent and automated
