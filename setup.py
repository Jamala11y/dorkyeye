#!/usr/bin/env python3
"""
Setup file for DorkEye - Open Source Intelligence (OSINT) Framework
"""

def main():
    """Display DorkEye setup information and tools"""
    print("\n" + "="*70)
    print(" "*15 + "DorkEye - Open Source Intelligence (OSINT) Framework")
    print("="*70)
    
    print("\n📋 PROJECT INFORMATION:")
    print("  Name: DorkEye")
    print("  Version: 1.0.0")
    print("  Author: DorkEye Team")
    print("  License: MIT")
    print("  Description: Python-based OSINT framework for automated Google Dorking")
    print("               and advanced security analysis")
    print("  Python Required: >=3.8")
    
    print("\n🎯 CORE FEATURES:")
    print("  ✓ Interactive Configuration Wizard")
    print("  ✓ Advanced Dork Generator (Google, Bing, DuckDuckGo)")
    print("  ✓ Multi-Agent Analysis Pipeline")
    print("  ✓ Security Vulnerability Detection")
    print("  ✓ HTML/JSON Report Generation")
    print("  ✓ API Integration Support")
    
    print("\n🔧 CORE MODULES:")
    print("  • main.py                - Application entry point")
    print("  • wizard.py              - Interactive configuration wizard")
    print("  • dork_generator.py      - Google dork query generation")
    print("  • analyzer.py            - Multi-agent analysis pipeline")
    print("  • scanner.py             - Security vulnerability scanning")
    print("  • report_generator.py    - HTML/JSON report generation")
    print("  • api_integrations.py    - External API integrations")
    print("  • config_manager.py      - Configuration management")
    print("  • logger.py              - Logging system")
    
    print("\n🔍 ANALYSIS AGENTS:")
    print("  • SQLi Detection Agent        - SQL Injection vulnerabilities")
    print("  • XSS Detection Agent         - Cross-Site Scripting detection")
    print("  • Secrets Detection Agent     - Exposed credentials & API keys")
    print("  • CSRF Detection Agent        - Cross-Site Request Forgery")
    print("  • Path Traversal Agent        - Directory traversal detection")
    print("  • Result Aggregator           - Unified findings aggregation")
    
    print("\n🌐 DATA SOURCES & APIs:")
    print("  Search Engines:")
    print("    - Google Search (Primary)")
    print("    - Bing Search")
    print("    - DuckDuckGo")
    print("  ")
    print("  Third-Party APIs:")
    print("    - Shodan              (IoT/service discovery)")
    print("    - Censys              (Certificates & IP enumeration)")
    print("    - ZoomEye             (Web app fingerprinting)")
    print("    - FOFA                (Web application search)")
    print("    - VirusTotal          (Malware & URL analysis)")
    print("    - Have I Been Pwned   (Breach database)")
    print("  ")
    print("  Public Databases:")
    print("    - GitHub              (Source code search)")
    print("    - WHOIS               (Domain/IP info)")
    print("    - DNS Records         (Subdomain enumeration)")
    print("    - Public Records      (Business registration)")
    
    print("\n📦 KEY DEPENDENCIES:")
    print("  • requests >= 2.28.0          - HTTP library")
    print("  • beautifulsoup4 >= 4.11.0    - HTML/XML parsing")
    print("  • pandas >= 1.5.0             - Data manipulation")
    print("  • Jinja2 >= 3.1.0             - HTML templating")
    print("  • click >= 8.1.0              - CLI framework")
    print("  • selenium >= 4.10.0          - Browser automation")
    print("  • shodan >= 1.28.0            - Shodan API client")
    print("  • plotly >= 5.11.0            - Interactive visualization")
    print("  • PyYAML >= 6.0               - YAML configuration")
    print("  • python-dotenv >= 0.21.0     - Environment variables")
    
    print("\n🛡️ SECURITY SCANNING:")
    print("  ✓ SQL Injection (SQLi)        - UNION-based, Boolean-based, Time-based")
    print("  ✓ XSS Vulnerabilities         - Script tags, event handlers, DOM-based")
    print("  ✓ Exposed Credentials         - API keys, passwords, tokens")
    print("  ✓ CSRF Vulnerabilities        - Token validation, SameSite analysis")
    print("  ✓ Path Traversal              - Directory traversal patterns")
    print("  ✓ Secrets Detection           - PII and sensitive data exposure")
    
    print("\n📊 OUTPUT FORMATS:")
    print("  • HTML (Interactive reports with filtering)")
    print("  • JSON (Machine-readable format)")
    print("  • CSV (Spreadsheet compatible)")
    print("  • PDF (Portable document format)")
    
    print("\n📁 PROJECT STRUCTURE:")
    print("  DorkEye/")
    print("  ├── src/dorkeye/           (Source code)")
    print("  ├── tests/                 (Unit tests)")
    print("  ├── config/                (Configuration files)")
    print("  ├── docs/                  (Documentation)")
    print("  ├── requirements.txt       (Dependencies)")
    print("  ├── setup.py              (Setup configuration)")
    print("  └── README.md             (Project documentation)")
    
    print("\n🚀 INSTALLATION:")
    print("  Option 1 - Install as package:")
    print("    pip install -e .")
    print("  ")
    print("  Option 2 - Install from source:")
    print("    python setup.py install")
    print("  ")
    print("  Option 3 - Docker deployment:")
    print("    docker build -t dorkeye:1.0.0 .")
    print("    docker run -it dorkeye:1.0.0")
    
    print("\n📚 DOCUMENTATION FILES:")
    print("  • README.md                      - Quick start guide")
    print("  • ARCHITECTURE_DESIGN.md         - Technical architecture")
    print("  • DATA_SOURCES_GUIDE.md          - API and data source reference")
    print("  • DEPLOYMENT_GUIDE.md            - Installation & deployment")
    print("  • TESTING_PLAN.md                - Testing strategy")
    print("  • ETHICS_AND_LEGAL.md            - Legal & compliance guidelines")
    print("  • OSINT_TOOL_DOCUMENTATION.md    - Comprehensive documentation")
    print("  • DOCUMENTATION_INDEX.md         - Documentation index")
    
    print("\n⚖️ LEGAL & COMPLIANCE:")
    print("  • Licensed under MIT License")
    print("  • Compliant with CFAA, GDPR, CCPA")
    print("  • Responsible disclosure process included")
    print("  • Designed for authorized security testing only")
    
    print("\n💾 GETTING STARTED:")
    print("  1. Run configuration wizard:")
    print("     python -m dorkeye --wizard")
    print("  ")
    print("  2. Generate dorks:")
    print("     python -m dorkeye --generate 'keywords'")
    print("  ")
    print("  3. View configuration:")
    print("     python -m dorkeye --show-config")
    
    print("\n" + "="*70)
    print("For more information, visit: https://github.com/Jamala11y/dorkyeye")
    print("="*70 + "\n")
    
    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
    
    # Import setuptools only if needed for installation
    import sys
    if any(arg in sys.argv for arg in ['install', 'develop', 'bdist', 'sdist', 'egg_info']):
        from setuptools import setup, find_packages
        
        try:
            with open("README.md", "r", encoding="utf-8") as fh:
                long_description = fh.read()
        except FileNotFoundError:
            long_description = "Python-based OSINT Framework for Automated Google Dorking"
        
        setup(
            name="DorkEye",
            version="1.0.0",
            author="DorkEye Team",
            author_email="info@dorkeye.com",
            description="Python-based OSINT Framework for Automated Google Dorking",
            long_description=long_description,
            long_description_content_type="text/markdown",
            url="https://github.com/Jamala11y/dorkyeye",
            packages=find_packages(where="src"),
            package_dir={"": "src"},
            classifiers=[
                "Programming Language :: Python :: 3",
                "Programming Language :: Python :: 3.8",
                "Programming Language :: Python :: 3.9",
                "Programming Language :: Python :: 3.10",
                "Programming Language :: Python :: 3.11",
                "License :: OSI Approved :: MIT License",
                "Operating System :: OS Independent",
                "Intended Audience :: Developers",
                "Intended Audience :: System Administrators",
                "Topic :: Security",
                "Topic :: Internet",
            ],
            python_requires=">=3.8",
            install_requires=[
                "requests>=2.28.0",
                "beautifulsoup4>=4.11.0",
                "lxml>=4.9.0",
                "selenium>=4.10.0",
                "Jinja2>=3.1.0",
                "click>=8.1.0",
                "colorama>=0.4.6",
                "tabulate>=0.9.0",
                "pydantic>=1.10.0",
                "python-dotenv>=0.21.0",
                "PyYAML>=6.0",
            ],
            entry_points={
                "console_scripts": [
                    "dorkeye=dorkeye.main:main",
                ],
            },
        )
