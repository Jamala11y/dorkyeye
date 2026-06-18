#!/usr/bin/env python3
"""
DorkEye Requirements

Python package requirements for the DorkEye OSINT framework.
"""

def display_requirements():
    """Display project requirements information"""
    
    requirements_content = """
# DorkEye Requirements

## Python Package Dependencies

### Core Dependencies
- requests>=2.28.0          # HTTP library
- beautifulsoup4>=4.11.0    # HTML/XML parsing
- selenium>=4.8.0           # Browser automation (optional)
- httpx>=0.23.0             # Alternative HTTP client

### Data Processing
- pandas>=1.5.0             # Data manipulation
- numpy>=1.23.0             # Numerical operations
- regex>=2022.10.0          # Advanced pattern matching

### API Integrations
- shodan>=1.28.0            # Shodan API client
- censys>=2.1.0             # Censys API client (optional)
- certifi>=2022.12.7        # SSL certificate handling

### Data Analysis
- scikit-learn>=1.1.0       # Machine learning (optional)
- textblob>=0.17.0          # NLP for pattern analysis

### Reporting & Output
- jinja2>=3.1.0             # HTML template rendering
- plotly>=5.11.0            # Interactive visualizations
- python-docx>=0.8.11       # Word document generation (optional)

### Utilities
- python-dotenv>=0.21.0     # Environment variable management
- pyyaml>=6.0               # YAML configuration
- colorama>=0.4.6           # Colored CLI output
- tqdm>=4.64.0              # Progress bars
- click>=8.1.0              # CLI framework

### Testing & Quality (Development)
- pytest>=7.2.0             # Unit testing
- pytest-cov>=4.0.0         # Coverage reporting
- black>=22.10.0            # Code formatting
- flake8>=5.0.0             # Linting
- mypy>=0.990               # Type checking

## System Requirements

### Operating System
- Linux (Ubuntu 20.04+, CentOS 8+)
- Windows 10/11
- macOS 10.15+

### Python Version
- Python 3.8 or higher
- Recommended: Python 3.10+

### Hardware
- CPU: 2+ cores
- RAM: 2GB minimum, 4GB+ recommended
- Storage: 500MB minimum, 2GB+ recommended
- Network: Internet connection required

### Software
- pip (Python package manager)
- Git (for version control)
- Docker (for containerized deployment - optional)
- PostgreSQL (for database backend - optional)

## Installation

### From requirements.txt
```bash
pip install -r requirements.txt
```

### Development Installation
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Docker
```bash
docker build -t dorkeye:1.0.0 .
```

## Version History

- v1.0.0 (2026-06-17): Initial release with core functionality

## License

MIT License

---

**Last Updated**: 2026-06-17
"""
    
    print(requirements_content)


if __name__ == "__main__":
    display_requirements()
    input("\nPress Enter to exit...")
