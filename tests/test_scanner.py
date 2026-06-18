"""
Tests for security scanner module
"""

import unittest
from src.dorkeye import SecurityScanner


class TestSecurityScanner(unittest.TestCase):
    """Test SecurityScanner class"""
    
    def setUp(self):
        self.scanner = SecurityScanner()
    
    def test_sqli_detection(self):
        """Test SQL injection detection"""
        content = "SELECT * FROM users WHERE id=1 OR 1=1"
        findings = self.scanner.scan_sqli(content)
        
        self.assertGreater(len(findings), 0)
        self.assertEqual(findings[0].type, "SQL Injection")
        self.assertEqual(findings[0].severity, "CRITICAL")
    
    def test_xss_detection(self):
        """Test XSS detection"""
        content = "<script>alert('XSS')</script>"
        findings = self.scanner.scan_xss(content)
        
        self.assertGreater(len(findings), 0)
        self.assertEqual(findings[0].type, "Cross-Site Scripting (XSS)")
        self.assertEqual(findings[0].severity, "HIGH")
    
    def test_credential_detection(self):
        """Test credential detection"""
        content = 'password = "secretpassword123"'
        findings = self.scanner.scan_credentials(content)
        
        self.assertGreater(len(findings), 0)
        self.assertEqual(findings[0].type, "Exposed Credentials")
        self.assertEqual(findings[0].severity, "CRITICAL")
    
    def test_path_traversal_detection(self):
        """Test path traversal detection"""
        content = "../../../etc/passwd"
        findings = self.scanner.scan_path_traversal(content)
        
        self.assertGreater(len(findings), 0)
        self.assertEqual(findings[0].type, "Path Traversal")
    
    def test_csrf_detection(self):
        """Test CSRF detection"""
        content = '<form method="post"><input type="text" name="name"></form>'
        findings = self.scanner.scan_csrf(content)
        
        self.assertGreater(len(findings), 0)
        self.assertEqual(findings[0].type, "Cross-Site Request Forgery (CSRF)")
    
    def test_all_scans(self):
        """Test running all scans"""
        content = """
        SELECT * FROM users OR 1=1;
        <script>alert('XSS')</script>
        password = "secret"
        ../../../etc/passwd
        """
        
        findings = self.scanner.scan_all(content)
        
        self.assertGreater(len(findings), 0)
    
    def test_findings_accumulation(self):
        """Test that findings accumulate"""
        self.scanner.scan_sqli("OR 1=1")
        self.scanner.scan_xss("<script>test</script>")
        
        findings = self.scanner.get_findings()
        
        self.assertGreaterEqual(len(findings), 2)
    
    def test_clear_findings(self):
        """Test clearing findings"""
        self.scanner.scan_sqli("OR 1=1")
        self.scanner.clear_findings()
        
        findings = self.scanner.get_findings()
        
        self.assertEqual(len(findings), 0)


if __name__ == "__main__":
    unittest.main()
