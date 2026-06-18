"""
Security scanner for vulnerability detection
"""

import re
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class Vulnerability:
    """Represents a vulnerability finding"""
    type: str
    severity: str
    location: str
    pattern: str
    description: str


class SecurityScanner:
    """Scan for security vulnerabilities"""
    
    # SQL Injection patterns
    SQLI_PATTERNS = [
        r"(?i)(union.*select|select.*from|drop.*table|insert.*into|update.*set|delete.*from)",
        r"(?i)(\bor\b.*=.*|and.*=.*|1\s*=\s*1|' or '1'='1)",
        r"(?i)(;.*\b(drop|delete|update|insert)\b|--|#)",
    ]
    
    # XSS patterns
    XSS_PATTERNS = [
        r"<script[^>]*>.*?</script>",
        r"javascript:",
        r"on\w+\s*=",
        r"<iframe[^>]*>",
        r"<img[^>]*on\w+",
    ]
    
    # Credential patterns
    CREDENTIAL_PATTERNS = [
        r"(?i)(password|passwd|pwd)\s*[=:]\s*['\"]?([^'\";\s]+)",
        r"(?i)(api[_-]?key|api[_-]?token)\s*[=:]\s*['\"]?([^'\";\s]+)",
        r"(?i)(secret[_-]?key|secret)\s*[=:]\s*['\"]?([^'\";\s]+)",
        r"(?i)(token|auth)\s*[=:]\s*['\"]?([^'\";\s]+)",
    ]
    
    # CSRF patterns
    CSRF_PATTERNS = [
        r"<form[^>]*method\s*=\s*['\"]?post['\"]?[^>]*>(?!.*csrf)",
        r"(?i)get\s+/.*\?[^>]*(?!csrf)",
    ]
    
    # Path traversal patterns
    PATH_TRAVERSAL_PATTERNS = [
        r"\.\./",
        r"\.\.",
        r"%2e%2e",
        r"..\\",
    ]
    
    def __init__(self):
        self.findings: List[Vulnerability] = []
    
    def scan_sqli(self, content: str, url: str = "") -> List[Vulnerability]:
        """Scan for SQL injection vulnerabilities"""
        vulns = []
        for pattern in self.SQLI_PATTERNS:
            matches = re.finditer(pattern, content)
            for match in matches:
                vuln = Vulnerability(
                    type="SQL Injection",
                    severity="CRITICAL",
                    location=url,
                    pattern=match.group(0),
                    description=f"Potential SQL injection found: {match.group(0)[:50]}"
                )
                vulns.append(vuln)
                self.findings.append(vuln)
        return vulns
    
    def scan_xss(self, content: str, url: str = "") -> List[Vulnerability]:
        """Scan for XSS vulnerabilities"""
        vulns = []
        for pattern in self.XSS_PATTERNS:
            matches = re.finditer(pattern, content)
            for match in matches:
                vuln = Vulnerability(
                    type="Cross-Site Scripting (XSS)",
                    severity="HIGH",
                    location=url,
                    pattern=match.group(0),
                    description=f"Potential XSS vulnerability found: {match.group(0)[:50]}"
                )
                vulns.append(vuln)
                self.findings.append(vuln)
        return vulns
    
    def scan_credentials(self, content: str, url: str = "") -> List[Vulnerability]:
        """Scan for exposed credentials"""
        vulns = []
        for pattern in self.CREDENTIAL_PATTERNS:
            matches = re.finditer(pattern, content)
            for match in matches:
                vuln = Vulnerability(
                    type="Exposed Credentials",
                    severity="CRITICAL",
                    location=url,
                    pattern=match.group(0),
                    description=f"Potential exposed credential: {match.group(1)}"
                )
                vulns.append(vuln)
                self.findings.append(vuln)
        return vulns
    
    def scan_csrf(self, content: str, url: str = "") -> List[Vulnerability]:
        """Scan for CSRF vulnerabilities"""
        vulns = []
        for pattern in self.CSRF_PATTERNS:
            matches = re.finditer(pattern, content)
            for match in matches:
                vuln = Vulnerability(
                    type="Cross-Site Request Forgery (CSRF)",
                    severity="MEDIUM",
                    location=url,
                    pattern=match.group(0),
                    description="Potential CSRF vulnerability - no CSRF token detected"
                )
                vulns.append(vuln)
                self.findings.append(vuln)
        return vulns
    
    def scan_path_traversal(self, content: str, url: str = "") -> List[Vulnerability]:
        """Scan for path traversal vulnerabilities"""
        vulns = []
        for pattern in self.PATH_TRAVERSAL_PATTERNS:
            matches = re.finditer(pattern, content)
            for match in matches:
                vuln = Vulnerability(
                    type="Path Traversal",
                    severity="HIGH",
                    location=url,
                    pattern=match.group(0),
                    description=f"Potential path traversal found: {match.group(0)}"
                )
                vulns.append(vuln)
                self.findings.append(vuln)
        return vulns
    
    def scan_all(self, content: str, url: str = "") -> List[Vulnerability]:
        """Run all security scans"""
        vulns = []
        vulns.extend(self.scan_sqli(content, url))
        vulns.extend(self.scan_xss(content, url))
        vulns.extend(self.scan_credentials(content, url))
        vulns.extend(self.scan_csrf(content, url))
        vulns.extend(self.scan_path_traversal(content, url))
        return vulns
    
    def get_findings(self) -> List[Vulnerability]:
        """Get all findings"""
        return self.findings.copy()
    
    def clear_findings(self) -> None:
        """Clear all findings"""
        self.findings = []
