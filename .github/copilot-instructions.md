<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## DorkEye Project Setup Instructions

### Project Overview
DorkEye is a comprehensive Python-based OSINT (Open Source Intelligence) framework for automated Google Dorking and advanced security analysis.

### Key Features
- Interactive wizard for guided configuration
- Advanced dork generator for search queries
- Multi-agent analysis pipeline with SQLi detection
- Secrets scanning and security analysis
- HTML report export with selective result saving
- Integration with external APIs (Shodan, Censys, ZoomEye, FOFA, DorkGenius, DorkGPT)

### Project Structure
```
DorkEye/
├── src/dorkeye/          # Main source code
├── tests/                # Unit tests
├── docs/                 # Documentation
├── config/               # Configuration files
├── requirements.txt      # Python dependencies
├── setup.py             # Package setup
└── README.md            # Project documentation
```

### Development Workflow

#### 1. Environment Setup
- Create Python virtual environment
- Install dependencies from requirements.txt
- Run configuration wizard: `python -m dorkeye.main --wizard`

#### 2. Key Modules
- `main.py` - Application entry point
- `wizard.py` - Interactive configuration
- `dork_generator.py` - Search query generation
- `scanner.py` - Security vulnerability scanning
- `analyzer.py` - Multi-agent analysis pipeline
- `report_generator.py` - Report generation
- `api_integrations.py` - External API integrations
- `config_manager.py` - Configuration management

#### 3. Common Tasks
- Generate dorks: `python -m dorkeye.main --generate "keywords"`
- View config: `python -m dorkeye.main --show-config`
- Run tests: `pytest tests/`

### Code Standards
- Follow PEP 8 style guide
- Add docstrings to all functions and classes
- Use type hints for better code clarity
- Include error handling and logging

### Testing
- Unit tests in `tests/` directory
- Ensure all tests pass before committing
- Use pytest for test execution

### API Key Management
- Store API keys in `config/dorkeye_config.json`
- Never commit API keys to version control
- Use `.gitignore` to exclude config files

### Security Scanning Capabilities
- SQL Injection (SQLi) detection
- Cross-Site Scripting (XSS) detection
- Cross-Site Request Forgery (CSRF) detection
- Path Traversal detection
- Exposed Credentials detection

### Report Generation
- HTML reports with interactive interface
- JSON export for data processing
- Selective filtering by severity and type
- Customizable output directory

### Next Steps for Development
1. Implement web scraping functionality
2. Add database support for storing dorks and results
3. Enhance CLI with interactive shell
4. Add proxy support for requests
5. Implement batch processing capabilities
6. Add screenshot functionality
7. Expand API integrations

### Useful Commands
```bash
# Setup
pip install -r requirements.txt

# Run wizard
python -m dorkeye.main --wizard

# Generate dorks
python -m dorkeye.main --generate "keyword"

# Show config
python -m dorkeye.main --show-config

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src/dorkeye
```

### Documentation
- See README.md for comprehensive documentation
- Each module has detailed docstrings
- Examples provided in module files

