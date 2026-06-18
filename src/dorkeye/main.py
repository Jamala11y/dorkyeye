"""
Main DorkEye application entry point
"""

import sys
import argparse
from typing import Dict, Optional
from .wizard import ConfigWizard
from .dork_generator import DorkGenerator
from .analyzer import MultiAgentAnalyzer
from .report_generator import ReportGenerator
from .config_manager import ConfigManager
from .logger import logger


class DorkEye:
    """Main DorkEye application class"""
    
    def __init__(self, config_file: Optional[str] = None):
        self.config_manager = ConfigManager(config_file)
        self.dork_generator = DorkGenerator()
        self.analyzer = MultiAgentAnalyzer()
        self.report_generator = ReportGenerator()
    
    def run_wizard(self) -> None:
        """Run interactive configuration wizard"""
        wizard = ConfigWizard()
        wizard.run_interactive()
        logger.info("Configuration setup completed")
    
    def generate_dorks(
        self,
        keywords: list,
        filetype: Optional[str] = None,
        site: Optional[str] = None
    ) -> list:
        """Generate dorks"""
        dorks = []
        
        # Generate basic dorks
        dork = self.dork_generator.generate_basic_dork(keywords, filetype, site)
        dorks.append(dork)
        
        # Generate specialized dorks
        dorks.append(self.dork_generator.generate_sqli_dork(site))
        dorks.append(self.dork_generator.generate_config_dork(site))
        dorks.append(self.dork_generator.generate_backup_dork(site))
        dorks.append(self.dork_generator.generate_credential_dork(site))
        
        logger.info(f"Generated {len(dorks)} dorks")
        return dorks
    
    def analyze_content(self, content: str, url: str = "") -> Dict:
        """Analyze content for security vulnerabilities"""
        data = {
            "content": content,
            "url": url
        }
        
        result = self.analyzer.analyze(data)
        logger.info(f"Analysis complete: {result['summary'].get('total_findings')} findings")
        
        return result
    
    def generate_report(
        self,
        title: str,
        data: Dict,
        format: str = "html",
        filters: Optional[Dict] = None
    ) -> str:
        """Generate report"""
        if format == "html":
            filepath = self.report_generator.generate_html_report(title, data, filters)
        elif format == "json":
            filepath = self.report_generator.generate_json_report(title, data, filters)
        else:
            logger.error(f"Unsupported format: {format}")
            return ""
        
        logger.info(f"Report generated: {filepath}")
        return filepath
    
    def show_config(self) -> None:
        """Display current configuration"""
        config = self.config_manager.to_dict()
        print("\n" + "="*60)
        print("Current Configuration")
        print("="*60)
        
        import json
        print(json.dumps(config, indent=2))
        print("="*60 + "\n")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="DorkEye - Python-based OSINT Framework for Automated Google Dorking",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --wizard                    # Run configuration wizard
  python main.py --show-config               # Show current configuration
  python main.py --generate "sql injection"  # Generate SQL injection dorks
        """
    )
    
    parser.add_argument("--wizard", action="store_true", help="Run configuration wizard")
    parser.add_argument("--show-config", action="store_true", help="Show current configuration")
    parser.add_argument("--generate", type=str, help="Generate dorks for keywords")
    parser.add_argument("--config", type=str, help="Path to configuration file")
    
    args = parser.parse_args()
    
    # Initialize DorkEye
    dorkeye = DorkEye(args.config)
    
    # Handle commands
    if args.wizard:
        dorkeye.run_wizard()
    elif args.show_config:
        dorkeye.show_config()
    elif args.generate:
        keywords = args.generate.split()
        dorks = dorkeye.generate_dorks(keywords)
        print("\nGenerated Dorks:")
        print("="*60)
        for i, dork in enumerate(dorks, 1):
            print(f"{i}. {dork}")
        print("="*60 + "\n")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
