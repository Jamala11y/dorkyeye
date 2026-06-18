"""
Dork generator for building custom search queries
"""

from typing import List, Dict, Optional
import random


class DorkGenerator:
    """Generate Google dorks and other search engine queries"""
    
    # Common search patterns
    PATTERNS = {
        "filetype": "filetype:{ext}",
        "inurl": "inurl:{keyword}",
        "intext": "intext:{keyword}",
        "intitle": "intitle:{keyword}",
        "site": "site:{domain}",
        "cache": "cache:{domain}",
        "related": "related:{domain}",
    }
    
    OPERATORS = {
        "AND": " ",
        "OR": " OR ",
        "NOT": " -",
        "EXACT": '"{text}"'
    }
    
    # Common file extensions for discovery
    FILE_TYPES = [
        "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx",
        "zip", "rar", "tar", "gz", "7z",
        "sql", "db", "bak", "backup",
        "log", "txt", "cfg", "conf", "config",
        "xml", "json", "yaml", "yml",
        "php", "asp", "aspx", "jsp", "py", "rb"
    ]
    
    # Common keywords for sensitive data
    SENSITIVE_KEYWORDS = [
        "password", "admin", "login", "secret", "api_key",
        "database", "backup", "config", "credential",
        "private_key", "token", "secret_key"
    ]
    
    def __init__(self):
        self.generated_dorks = []
    
    def generate_basic_dork(
        self,
        keywords: List[str],
        filetype: Optional[str] = None,
        site: Optional[str] = None,
        operator: str = "AND"
    ) -> str:
        """Generate a basic dork query"""
        query_parts = []
        
        for keyword in keywords:
            query_parts.append(f'"{keyword}"' if " " in keyword else keyword)
        
        query = f" {operator} ".join(query_parts)
        
        if filetype:
            query += f" {self.PATTERNS['filetype'].format(ext=filetype)}"
        
        if site:
            query += f" {self.PATTERNS['site'].format(domain=site)}"
        
        self.generated_dorks.append(query)
        return query
    
    def generate_sqli_dork(self, domain: Optional[str] = None) -> str:
        """Generate SQL injection detection dork"""
        sqli_patterns = [
            'inurl:"id=" intext:"mysql_fetch_array"',
            'inurl:"id=" "Warning: mysql_fetch_array()"',
            'inurl:"id=" "Warning: mysql"',
            'inurl:"search.php" intext:"Welcome"',
            'inurl:"product.php" intext:"Welcome"'
        ]
        
        dork = random.choice(sqli_patterns)
        if domain:
            dork = f"site:{domain} {dork}"
        
        self.generated_dorks.append(dork)
        return dork
    
    def generate_config_dork(self, domain: Optional[str] = None) -> str:
        """Generate configuration file discovery dork"""
        config_patterns = [
            'inurl:"wp-config.php"',
            'inurl:".env"',
            'inurl:"config.php" filetype:php',
            'inurl:"database.yml"',
            'inurl:"settings.py"'
        ]
        
        dork = random.choice(config_patterns)
        if domain:
            dork = f"site:{domain} {dork}"
        
        self.generated_dorks.append(dork)
        return dork
    
    def generate_backup_dork(self, domain: Optional[str] = None) -> str:
        """Generate backup file discovery dork"""
        dork = 'filetype:bak OR filetype:backup OR filetype:sql'
        if domain:
            dork = f"site:{domain} {dork}"
        
        self.generated_dorks.append(dork)
        return dork
    
    def generate_credential_dork(self, domain: Optional[str] = None) -> str:
        """Generate credential discovery dork"""
        cred_keywords = [
            'password list',
            'username password',
            'admin password',
            'database password'
        ]
        
        keyword = random.choice(cred_keywords)
        dork = f'intext:"{keyword}"'
        if domain:
            dork = f"site:{domain} {dork}"
        
        self.generated_dorks.append(dork)
        return dork
    
    def generate_advanced_dork(
        self,
        keywords: List[str],
        filters: Dict[str, str]
    ) -> str:
        """Generate advanced dork with multiple filters"""
        query = ' AND '.join(f'"{kw}"' for kw in keywords)
        
        for filter_type, filter_value in filters.items():
            if filter_type in self.PATTERNS:
                pattern = self.PATTERNS[filter_type]
                query += f" {pattern.format(ext=filter_value) if 'ext' in pattern else pattern.format(keyword=filter_value, domain=filter_value)}"
        
        self.generated_dorks.append(query)
        return query
    
    def get_all_generated(self) -> List[str]:
        """Get all generated dorks"""
        return self.generated_dorks.copy()
    
    def clear_history(self) -> None:
        """Clear generation history"""
        self.generated_dorks = []
