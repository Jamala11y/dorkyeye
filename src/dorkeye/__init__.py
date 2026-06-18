"""
DorkEye - Python-based OSINT Framework for Automated Google Dorking
"""

__version__ = "1.0.0"
__author__ = "DorkEye Team"
__email__ = "info@dorkeye.com"
__license__ = "MIT"

from .main import DorkEye
from .wizard import ConfigWizard
from .dork_generator import DorkGenerator
from .analyzer import MultiAgentAnalyzer
from .scanner import SecurityScanner
from .report_generator import ReportGenerator

__all__ = [
    "DorkEye",
    "ConfigWizard",
    "DorkGenerator",
    "MultiAgentAnalyzer",
    "SecurityScanner",
    "ReportGenerator",
]
