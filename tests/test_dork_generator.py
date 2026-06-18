"""
Tests for dork generator module
"""

import unittest
from src.dorkeye import DorkGenerator


class TestDorkGenerator(unittest.TestCase):
    """Test DorkGenerator class"""
    
    def setUp(self):
        self.generator = DorkGenerator()
    
    def test_basic_dork_generation(self):
        """Test basic dork generation"""
        keywords = ["admin", "login"]
        dork = self.generator.generate_basic_dork(keywords)
        
        self.assertIsNotNone(dork)
        self.assertIn("admin", dork)
        self.assertIn("login", dork)
    
    def test_sqli_dork_generation(self):
        """Test SQL injection dork"""
        dork = self.generator.generate_sqli_dork()
        
        self.assertIsNotNone(dork)
        self.assertTrue(len(dork) > 0)
    
    def test_config_dork_generation(self):
        """Test configuration file dork"""
        dork = self.generator.generate_config_dork()
        
        self.assertIsNotNone(dork)
        self.assertTrue(len(dork) > 0)
    
    def test_backup_dork_generation(self):
        """Test backup file dork"""
        dork = self.generator.generate_backup_dork()
        
        self.assertIsNotNone(dork)
        self.assertTrue(len(dork) > 0)
    
    def test_credential_dork_generation(self):
        """Test credential discovery dork"""
        dork = self.generator.generate_credential_dork()
        
        self.assertIsNotNone(dork)
        self.assertTrue(len(dork) > 0)
    
    def test_dork_with_site_filter(self):
        """Test dork generation with site filter"""
        keywords = ["admin"]
        site = "example.com"
        
        dork = self.generator.generate_basic_dork(keywords, site=site)
        
        self.assertIn("site:example.com", dork)
    
    def test_dork_history(self):
        """Test dork generation history"""
        self.generator.generate_basic_dork(["test"])
        self.generator.generate_sqli_dork()
        
        history = self.generator.get_all_generated()
        
        self.assertEqual(len(history), 2)
    
    def test_clear_history(self):
        """Test clearing dork history"""
        self.generator.generate_basic_dork(["test"])
        self.generator.clear_history()
        
        history = self.generator.get_all_generated()
        
        self.assertEqual(len(history), 0)


if __name__ == "__main__":
    unittest.main()
