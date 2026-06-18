#!/usr/bin/env python3
"""
DorkEye Deployment & Getting Started Guide

Version: 1.0
Last Updated: 2026-06-17
"""

def display_deployment_guide():
    """Display the deployment and getting started guide"""
    
    guide_content = """
# DorkEye Deployment & Getting Started Guide

**Version**: 1.0  
**Last Updated**: 2026-06-17

---

## Prerequisites

### System Requirements

Operating System:
- Linux (Ubuntu 20.04+, CentOS 8+)
- Windows 10/11
- macOS 10.15+
- Docker (any supported platform)

Hardware Requirements:
- CPU: 2+ cores recommended
- RAM: 2GB minimum, 4GB+ recommended
- Storage: 500MB minimum, 2GB+ recommended
- Network: Internet connection required

### Software Requirements

- Python 3.8+ (for local installation)
- pip or conda (Python package manager)
- Git (for repository cloning)
- Docker & Docker Compose (for containerized deployment)

## Local Installation

### Step 1: Clone Repository

```bash
# Using HTTPS (no SSH key needed)
git clone https://github.com/yourusername/dorkeye.git
cd dorkeye

# Or using SSH (if configured)
git clone git@github.com:yourusername/dorkeye.git
cd dorkeye
```

### Step 2: Create Virtual Environment

```bash
# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\\Scripts\\Activate.ps1

# Windows (Command Prompt)
python -m venv venv
venv\\Scripts\\activate.bat
```

### Step 3: Install Dependencies

```bash
# Upgrade pip (recommended)
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Optional: Install development dependencies
pip install -r requirements-dev.txt
```

### Step 4: Verify Installation

```bash
# Check DorkEye version
python -m dorkeye --version

# Test basic functionality
python -m dorkeye --help
```

### Step 5: Run Configuration Wizard

```bash
# Start interactive setup
python -m dorkeye --wizard

# Follow prompts to configure:
# 1. API keys (Shodan, Censys, etc.)
# 2. Search engines
# 3. Analysis modules
# 4. Output preferences
```

## Docker Deployment

### Build & Run

```bash
# Navigate to repository
cd dorkeye

# Build Docker image
docker build -t dorkeye:1.0.0 .

# Run container (interactive mode)
docker run -it dorkeye:1.0.0

# Run with volume mount (persist config)
docker run -it \\
  -v $(pwd)/config:/app/config \\
  -v $(pwd)/reports:/app/reports \\
  dorkeye:1.0.0
```

## Configuration

### Configuration File Structure

Location: `config/dorkeye_config.json` (default)

```json
{
  "search_engines": {
    "google": {
      "enabled": true,
      "timeout": 10,
      "max_results": 100,
      "delay": 1
    }
  },
  "api_keys": {
    "shodan": "your_shodan_api_key",
    "censys": "your_censys_api_key"
  },
  "security_scanning": {
    "sqli_detection": true,
    "xss_detection": true,
    "csrf_detection": true,
    "secrets_scanning": true
  },
  "output": {
    "format": "html",
    "save_path": "./reports/"
  }
}
```

### Environment Variables

```bash
# .env file
DORKEYE_CONFIG_PATH=./config/dorkeye_config.json
DORKEYE_LOG_LEVEL=INFO
DORKEYE_TIMEOUT=30

# API Keys (optional - overrides config file)
SHODAN_API_KEY=your_key
CENSYS_API_KEY=your_key
```

## First Run

### Interactive Setup

```bash
# Start DorkEye in interactive mode
python -m dorkeye

# Main menu will display multiple options
```

### Quick Test Run

```bash
# Generate basic dorks
python -m dorkeye --dorks \\
  --keywords "admin" \\
  --site "example.com" \\
  --output test_dorks.txt

# Test analysis
python -m dorkeye --analyze \\
  --url "https://example.com/search.php?id=1" \\
  --output test_report.html
```

## Usage Examples

### Example 1: Generate Security Dorks

```bash
# Find SQL injection vulnerabilities
python -m dorkeye --dorks \\
  --keywords "id=" "user_id=" \\
  --site example.com \\
  --type sqli
```

### Example 2: Analyze Web Content

```bash
# Analyze single URL
python -m dorkeye --analyze \\
  --url "https://example.com/search.php?q=test" \\
  --output analysis_report.html
```

### Example 3: Run Full Scan

```bash
# Complete reconnaissance scan
python -m dorkeye --scan \\
  --keywords "admin" "api" "config" \\
  --site example.com \\
  --max-results 50 \\
  --output comprehensive_report.html
```

## Troubleshooting

### Common Issues

#### Issue 1: Import Errors

**Error**: `ModuleNotFoundError: No module named 'requests'`

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate  # Linux/macOS
venv\\Scripts\\activate     # Windows

# Install missing dependency
pip install requests

# Install all requirements
pip install -r requirements.txt
```

#### Issue 2: API Key Authentication Failure

**Error**: `Authentication failed for Shodan API`

**Solution**:
```bash
# Verify API key is correct
python -m dorkeye --config-show

# Update API key
python -m dorkeye --config-set api_keys.shodan "correct_key"

# Test connection
python -m dorkeye --api-test --service shodan
```

#### Issue 3: Rate Limiting

**Error**: `Rate limit exceeded for search engine`

**Solution**:
```bash
# Increase delay between requests
python -m dorkeye --config-set \\
  search_engines.google.delay 2

# Use different search engine
python -m dorkeye --dorks \\
  --keywords "admin" \\
  --engine duckduckgo
```

#### Issue 4: File Permission Errors

**Error**: `Permission denied when writing report`

**Solution**:
```bash
# Linux/macOS - Fix permissions
chmod 755 ./reports/
chmod 755 ./logs/

# Windows - Run as Administrator or check folder permissions
```

#### Issue 5: Connection Timeouts

**Error**: `Connection timeout error`

**Solution**:
```bash
# Increase timeout values
python -m dorkeye --config-set \\
  search_engines.google.timeout 15

# Check internet connection
ping google.com

# Check firewall/proxy settings
```

### Debug Mode

```bash
# Enable verbose logging
python -m dorkeye --debug

# Set logging level
python -m dorkeye --log-level DEBUG

# Save full debug log
python -m dorkeye --debug --log-file debug.log
```

## Maintenance

### Regular Maintenance Tasks

#### Weekly
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Check for security updates
pip install --upgrade pip
```

#### Monthly
```bash
# Clean old reports
find ./reports -type f -mtime +30 -delete

# Update API credentials if expired
python -m dorkeye --config-set api_keys.shodan "new_key"
```

#### Quarterly
```bash
# Update to latest version
git pull origin main
pip install --upgrade -r requirements.txt

# Run full test suite
pytest tests/ --cov

# Review and backup configurations
cp config/dorkeye_config.json config/backup_$(date +%Y%m%d).json
```

---

**Last Updated**: 2026-06-17
"""
    
    print(guide_content)


if __name__ == "__main__":
    display_deployment_guide()
    input("\nPress Enter to exit...")
