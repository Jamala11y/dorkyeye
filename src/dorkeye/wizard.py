"""
Interactive configuration wizard for DorkEye
"""

import os
from typing import Dict, Optional
from .config_manager import ConfigManager
from .logger import logger


class ConfigWizard:
    """Interactive setup wizard"""
    
    def __init__(self):
        self.config_manager = ConfigManager()
    
    def run_interactive(self) -> Dict:
        """Run interactive configuration wizard"""
        print("\n" + "="*60)
        print("       DorkEye - OSINT Framework Configuration Wizard")
        print("="*60 + "\n")
        
        config = self.config_manager.config.copy()
        
        # API Keys Configuration
        print("\n[1] API KEYS CONFIGURATION")
        print("-" * 60)
        config["api_keys"] = self._configure_api_keys()
        
        # Search Engine Configuration
        print("\n[2] SEARCH ENGINE CONFIGURATION")
        print("-" * 60)
        config["search_engines"] = self._configure_search_engines()
        
        # Security Scanning Configuration
        print("\n[3] SECURITY SCANNING CONFIGURATION")
        print("-" * 60)
        config["security_scanning"] = self._configure_security_scanning()
        
        # Output Configuration
        print("\n[4] OUTPUT CONFIGURATION")
        print("-" * 60)
        config["output"] = self._configure_output()
        
        # Save configuration
        self.config_manager.config = config
        self.config_manager.save_config()
        
        print("\n" + "="*60)
        print("Configuration saved successfully!")
        print(f"Config file: {self.config_manager.config_file}")
        print("="*60 + "\n")
        
        return config
    
    def _configure_api_keys(self) -> Dict:
        """Configure API keys"""
        api_keys = {}
        
        apis = [
            ("Shodan", "shodan"),
            ("Censys", "censys"),
            ("ZoomEye", "zoomeye"),
            ("FOFA", "fofa"),
            ("DorkGenius", "dorkgenius"),
            ("DorkGPT", "dorkgpt"),
            ("SearchDorks", "searchdorks")
        ]
        
        for display_name, api_name in apis:
            print(f"\nEnter {display_name} API key (press Enter to skip):")
            api_key = input(f"  {display_name} API Key: ").strip()
            api_keys[api_name] = api_key
        
        return api_keys
    
    def _configure_search_engines(self) -> Dict:
        """Configure search engines"""
        engines = {
            "google": {
                "enabled": self._yes_no_prompt("Enable Google search?", True),
                "timeout": int(input("Google timeout (seconds) [10]: ") or 10),
                "max_results": int(input("Google max results [100]: ") or 100)
            },
            "bing": {
                "enabled": self._yes_no_prompt("Enable Bing search?", True),
                "timeout": int(input("Bing timeout (seconds) [10]: ") or 10),
                "max_results": int(input("Bing max results [100]: ") or 100)
            },
            "duckduckgo": {
                "enabled": self._yes_no_prompt("Enable DuckDuckGo search?", True),
                "timeout": int(input("DuckDuckGo timeout (seconds) [10]: ") or 10),
                "max_results": int(input("DuckDuckGo max results [100]: ") or 100)
            }
        }
        
        return engines
    
    def _configure_security_scanning(self) -> Dict:
        """Configure security scanning options"""
        scanning = {
            "sqli_detection": self._yes_no_prompt("Enable SQL Injection detection?", True),
            "xss_detection": self._yes_no_prompt("Enable XSS detection?", True),
            "csrf_detection": self._yes_no_prompt("Enable CSRF detection?", True),
            "secrets_scanning": self._yes_no_prompt("Enable Secrets scanning?", True)
        }
        
        return scanning
    
    def _configure_output(self) -> Dict:
        """Configure output settings"""
        output = {
            "format": self._choose_option(
                "Select output format:",
                ["html", "json", "csv", "pdf"],
                "html"
            ),
            "save_path": input("Save path [reports/]: ").strip() or "reports/",
            "include_screenshots": self._yes_no_prompt("Include screenshots in report?", False)
        }
        
        return output
    
    @staticmethod
    def _yes_no_prompt(prompt: str, default: bool = True) -> bool:
        """Yes/No prompt"""
        default_text = "Y/n" if default else "y/N"
        response = input(f"{prompt} [{default_text}]: ").strip().lower()
        
        if not response:
            return default
        return response in ('y', 'yes')
    
    @staticmethod
    def _choose_option(prompt: str, options: list, default: str) -> str:
        """Choose from multiple options"""
        print(f"\n{prompt}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        
        choice = input(f"Select option [1-{len(options)}]: ").strip()
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return options[idx]
        except ValueError:
            pass
        
        return default
    
    def run_quick_setup(self) -> Dict:
        """Run quick setup with defaults"""
        logger.info("Running quick setup with defaults...")
        config = self.config_manager.config.copy()
        self.config_manager.config = config
        self.config_manager.save_config()
        return config
