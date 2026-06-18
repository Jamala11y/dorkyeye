# DorkEye Deployment & Getting Started Guide

**Version**: 1.0  
**Last Updated**: 2026-06-17

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Installation](#local-installation)
3. [Docker Deployment](#docker-deployment)
4. [Configuration](#configuration)
5. [First Run](#first-run)
6. [Usage Examples](#usage-examples)
7. [Troubleshooting](#troubleshooting)
8. [Maintenance](#maintenance)

---

## Prerequisites

### System Requirements

```
Operating System:
├─ Linux (Ubuntu 20.04+, CentOS 8+)
├─ Windows 10/11
├─ macOS 10.15+
└─ Docker (any supported platform)

Hardware Requirements:
├─ CPU: 2+ cores recommended
├─ RAM: 2GB minimum, 4GB+ recommended
├─ Storage: 500MB minimum, 2GB+ recommended
└─ Network: Internet connection required

Software Requirements:
├─ Python 3.8+ (for local installation)
├─ pip or conda (Python package manager)
├─ Git (for repository cloning)
└─ Docker & Docker Compose (for containerized deployment)
```

### Software Installation

#### Windows
```powershell
# Download Python 3.10 from python.org
# Run installer with "Add Python to PATH" checked

# Verify installation
python --version
pip --version

# Install Git (optional, for cloning)
# Download from git-scm.com
```

#### macOS
```bash
# Using Homebrew
brew install python@3.10
brew install git

# Verify installation
python3 --version
pip3 --version
```

#### Linux (Ubuntu/Debian)
```bash
# Update package manager
sudo apt update

# Install Python and pip
sudo apt install python3.10 python3-pip python3-venv

# Verify installation
python3 --version
pip3 --version

# Install Git
sudo apt install git
```

#### Linux (CentOS/RHEL)
```bash
# Install Python and pip
sudo yum install python3 python3-pip python3-venv

# Verify installation
python3 --version
pip3 --version
```

---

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
venv\Scripts\Activate.ps1

# Windows (Command Prompt)
python -m venv venv
venv\Scripts\activate.bat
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

---

## Docker Deployment

### Prerequisites

```bash
# Install Docker
# Visit: https://docs.docker.com/get-docker/

# Verify installation
docker --version
docker run hello-world
```

### Build & Run

```bash
# Navigate to repository
cd dorkeye

# Build Docker image
docker build -t dorkeye:1.0.0 .

# Run container (interactive mode)
docker run -it dorkeye:1.0.0

# Run with volume mount (persist config)
docker run -it \
  -v $(pwd)/config:/app/config \
  -v $(pwd)/reports:/app/reports \
  dorkeye:1.0.0

# Run with environment variables
docker run -it \
  -e SHODAN_API_KEY=your_key \
  -e CENSYS_API_KEY=your_key \
  dorkeye:1.0.0
```

### Docker Compose

**docker-compose.yml**:
```yaml
version: '3.8'

services:
  dorkeye:
    build: .
    image: dorkeye:1.0.0
    container_name: dorkeye-app
    volumes:
      - ./config:/app/config
      - ./reports:/app/reports
      - ./logs:/app/logs
    environment:
      - SHODAN_API_KEY=${SHODAN_API_KEY}
      - CENSYS_API_KEY=${CENSYS_API_KEY}
    stdin_open: true
    tty: true
    restart: unless-stopped

  # Optional: PostgreSQL for results storage
  postgres:
    image: postgres:14-alpine
    environment:
      - POSTGRES_DB=dorkeye
      - POSTGRES_USER=dorkeye
      - POSTGRES_PASSWORD=secure_password
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

**Run with Compose**:
```bash
# Create .env file
echo "SHODAN_API_KEY=your_key" > .env
echo "CENSYS_API_KEY=your_key" >> .env

# Start services
docker-compose up -d

# View logs
docker-compose logs -f dorkeye

# Stop services
docker-compose down
```

---

## Configuration

### Configuration File Structure

**Location**: `config/dorkeye_config.json` (default)

```json
{
  "search_engines": {
    "google": {
      "enabled": true,
      "timeout": 10,
      "max_results": 100,
      "delay": 1
    },
    "bing": {
      "enabled": true,
      "timeout": 10,
      "max_results": 100,
      "delay": 1
    },
    "duckduckgo": {
      "enabled": true,
      "timeout": 10,
      "max_results": 100
    }
  },
  "api_keys": {
    "shodan": "your_shodan_api_key",
    "censys": "your_censys_api_key",
    "zoomeye": "",
    "fofa": "",
    "virustotal": ""
  },
  "security_scanning": {
    "sqli_detection": true,
    "xss_detection": true,
    "csrf_detection": true,
    "secrets_scanning": true,
    "path_traversal": true
  },
  "output": {
    "format": "html",
    "save_path": "./reports/",
    "include_screenshots": false
  },
  "logging": {
    "level": "INFO",
    "file": "./logs/dorkeye.log"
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
VIRUSTOTAL_API_KEY=your_key

# Database (if using PostgreSQL)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=dorkeye
DB_USER=dorkeye
DB_PASSWORD=secure_password
```

### Configuration Management

```bash
# View current configuration
python -m dorkeye --config-show

# Set single value
python -m dorkeye --config-set api_keys.shodan "your_key"

# Reset to defaults
python -m dorkeye --config-reset

# Validate configuration
python -m dorkeye --config-validate
```

---

## First Run

### Interactive Setup

```bash
# Start DorkEye in interactive mode
python -m dorkeye

# Main menu will display:
# 1. Run Interactive Configuration Wizard
# 2. Generate Google Dorks
# 3. Scan Content for Vulnerabilities
# 4. Run Full Analysis Pipeline
# 5. Generate Reports
# 6. View Current Configuration
# 7. API Integration Setup
# 8. Exit
```

### Quick Test Run

```bash
# Generate basic dorks
python -m dorkeye --dorks \
  --keywords "admin" \
  --site "example.com" \
  --output test_dorks.txt

# Test analysis
python -m dorkeye --analyze \
  --url "https://example.com/search.php?id=1" \
  --output test_report.html
```

### Verify Setup

```bash
# Check configuration
python -m dorkeye --config-show

# Test API connections
python -m dorkeye --api-test

# Run diagnostic
python -m dorkeye --diagnostic
```

---

## Usage Examples

### Example 1: Generate Security Dorks

```bash
# Find SQL injection vulnerabilities
python -m dorkeye --dorks \
  --keywords "id=" "user_id=" \
  --site example.com \
  --type sqli

# Find exposed configuration files
python -m dorkeye --dorks \
  --keywords "web.config" ".env" \
  --filetype xml,txt \
  --site example.com

# Find backup files
python -m dorkeye --dorks \
  --keywords "backup" "old" "archive" \
  --site example.com
```

### Example 2: Analyze Web Content

```bash
# Analyze single URL
python -m dorkeye --analyze \
  --url "https://example.com/search.php?q=test" \
  --output analysis_report.html

# Analyze with specific agents
python -m dorkeye --analyze \
  --url "https://example.com/form" \
  --agents sqli xss secrets \
  --output security_report.html

# Analyze local file
python -m dorkeye --analyze \
  --file "./page.html" \
  --output file_analysis.html
```

### Example 3: Run Full Scan

```bash
# Complete reconnaissance scan
python -m dorkeye --scan \
  --keywords "admin" "api" "config" \
  --site example.com \
  --max-results 50 \
  --output comprehensive_report.html

# Scan with API integration
python -m dorkeye --scan \
  --keywords "exposed" \
  --include-apis shodan censys \
  --output full_osint_report.html
```

### Example 4: Generate Reports

```bash
# HTML report with filters
python -m dorkeye --report \
  --data analysis_results.json \
  --format html \
  --filter-severity CRITICAL HIGH \
  --output filtered_report.html

# Multiple format export
python -m dorkeye --report \
  --data analysis_results.json \
  --format html json csv \
  --output report_export
```

### Example 5: Programmatic Usage

```python
from dorkeye import DorkEye, DorkGenerator, SecurityScanner

# Initialize components
dorkeye = DorkEye()
generator = DorkGenerator()
scanner = SecurityScanner()

# Generate dorks
dorks = generator.generate_basic_dork(
    keywords=["admin", "login"],
    site="example.com",
    filetype="php"
)

# Analyze results
for dork in dorks:
    print(f"Dork: {dork}")

# Run full workflow
result = dorkeye.analyze_content(
    content="<vulnerable code>",
    url="http://example.com"
)

# Generate report
report = dorkeye.generate_report(
    title="Analysis Report",
    data=result,
    format="html"
)
```

---

## Troubleshooting

### Common Issues

#### Issue 1: Import Errors

**Error**: `ModuleNotFoundError: No module named 'requests'`

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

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
python -m dorkeye --config-set \
  search_engines.google.delay 2

# Use different search engine
python -m dorkeye --dorks \
  --keywords "admin" \
  --engine duckduckgo
```

#### Issue 4: File Permission Errors

**Error**: `Permission denied when writing report`

**Solution**:
```bash
# Linux/macOS - Fix permissions
chmod 755 ./reports/
chmod 755 ./logs/

# Windows - Run as Administrator
# Or check folder permissions
```

#### Issue 5: Connection Timeouts

**Error**: `Connection timeout error`

**Solution**:
```bash
# Increase timeout values
python -m dorkeye --config-set \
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

### Health Check

```bash
# Run diagnostics
python -m dorkeye --diagnostic

# Check all components
python -m dorkeye --health-check

# Validate configuration
python -m dorkeye --config-validate

# Test all APIs
python -m dorkeye --api-test-all
```

---

## Maintenance

### Regular Maintenance Tasks

#### Weekly
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Check for security updates
pip install --upgrade pip

# Review logs
tail -f ./logs/dorkeye.log

# Test basic functionality
python -m dorkeye --version
```

#### Monthly
```bash
# Clean old reports
find ./reports -type f -mtime +30 -delete

# Rotate logs
logrotate -f /etc/logrotate.d/dorkeye

# Update API credentials if expired
python -m dorkeye --config-set api_keys.shodan "new_key"

# Run full diagnostic
python -m dorkeye --diagnostic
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

# Security audit
python -m dorkeye --security-audit
```

### Backup Strategy

```bash
# Backup configuration
cp config/dorkeye_config.json config/dorkeye_config.backup.json

# Backup reports
tar -czf reports_backup_$(date +%Y%m%d).tar.gz ./reports/

# Backup database (if using PostgreSQL)
pg_dump dorkeye > dorkeye_backup_$(date +%Y%m%d).sql

# Automated backup with cron (Linux)
# Add to crontab: 0 2 * * * /path/to/backup_script.sh
```

### Upgrade Procedure

```bash
# 1. Backup current configuration
cp config/dorkeye_config.json config/dorkeye_config.v1.0.backup.json

# 2. Update repository
git pull origin main

# 3. Install new dependencies
pip install --upgrade -r requirements.txt

# 4. Run migrations (if applicable)
python -m dorkeye --migrate

# 5. Test functionality
python -m dorkeye --test

# 6. Restart services
docker-compose restart  # if using Docker
# or
systemctl restart dorkeye  # if using systemd
```

### Performance Optimization

```bash
# Monitor resource usage
python -m dorkeye --monitor

# Enable caching
python -m dorkeye --cache enabled

# Parallel processing
python -m dorkeye --parallel 4

# Memory optimization
python -m dorkeye --memory-optimize enabled
```

---

## Support Resources

### Documentation
- [Main Documentation](./OSINT_TOOL_DOCUMENTATION.md)
- [Architecture Design](./ARCHITECTURE_DESIGN.md)
- [Data Sources Guide](./DATA_SOURCES_GUIDE.md)
- [Testing Plan](./TESTING_PLAN.md)
- [Ethics & Legal](./ETHICS_AND_LEGAL.md)

### Community
- [GitHub Issues](https://github.com/yourusername/dorkeye/issues)
- [GitHub Discussions](https://github.com/yourusername/dorkeye/discussions)
- [Wiki](https://github.com/yourusername/dorkeye/wiki)

### Contact
- Email: support@dorkeye.com
- Security Issues: security@dorkeye.com

---

**Last Updated**: 2026-06-17
