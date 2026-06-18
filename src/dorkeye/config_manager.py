"""
Configuration management for DorkEye
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional


class ConfigManager:
    """Manage DorkEye configuration"""
    
    def __init__(self, config_file: Optional[str] = None):
        self.config_file = config_file or "config/dorkeye_config.json"
        self.config: Dict[str, Any] = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "search_engines": {
                "google": {
                    "enabled": True,
                    "timeout": 10,
                    "max_results": 100
                },
                "bing": {
                    "enabled": True,
                    "timeout": 10,
                    "max_results": 100
                },
                "duckduckgo": {
                    "enabled": True,
                    "timeout": 10,
                    "max_results": 100
                }
            },
            "api_keys": {
                "shodan": "",
                "censys": "",
                "zoomeye": "",
                "fofa": "",
                "dorkgenius": "",
                "dorkgpt": ""
            },
            "security_scanning": {
                "sqli_detection": True,
                "xss_detection": True,
                "csrf_detection": True,
                "secrets_scanning": True
            },
            "output": {
                "format": "html",
                "save_path": "reports/",
                "include_screenshots": False
            },
            "logging": {
                "level": "INFO",
                "file": "logs/dorkeye.log"
            }
        }
    
    def save_config(self) -> None:
        """Save configuration to file"""
        Path(self.config_file).parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k, {})
            else:
                return default
        return value if value else default
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
    
    def to_dict(self) -> Dict[str, Any]:
        """Get configuration as dictionary"""
        return self.config.copy()


# Global config manager instance
config_manager = ConfigManager()
