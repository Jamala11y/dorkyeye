"""
API integrations with external services
"""

import requests
from typing import List, Dict, Optional
from .logger import logger


class APIIntegration:
    """Base class for API integrations"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.session = requests.Session()
    
    def get(self, url: str, **kwargs) -> Optional[Dict]:
        """Make GET request"""
        try:
            response = self.session.get(url, timeout=10, **kwargs)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"API request failed: {e}")
            return None


class ShodanIntegration(APIIntegration):
    """Shodan API integration"""
    
    BASE_URL = "https://api.shodan.io"
    
    def search(self, query: str) -> Optional[Dict]:
        """Search Shodan"""
        params = {
            "query": query,
            "key": self.api_key
        }
        return self.get(f"{self.BASE_URL}/shodan/host/search", params=params)
    
    def host_info(self, ip: str) -> Optional[Dict]:
        """Get host information"""
        params = {"key": self.api_key}
        return self.get(f"{self.BASE_URL}/shodan/host/{ip}", params=params)


class CensysIntegration(APIIntegration):
    """Censys API integration"""
    
    BASE_URL = "https://api.censys.io/v2"
    
    def search(self, query: str, resource_type: str = "ipv4") -> Optional[Dict]:
        """Search Censys"""
        url = f"{self.BASE_URL}/{resource_type}/search"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        try:
            response = requests.get(
                url,
                params={"q": query},
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Censys search failed: {e}")
            return None


class ZoomEyeIntegration(APIIntegration):
    """ZoomEye API integration"""
    
    BASE_URL = "https://api.zoomeye.org"
    
    def search(self, query: str, page: int = 1) -> Optional[Dict]:
        """Search ZoomEye"""
        headers = {
            "Authorization": f"JWT {self.api_key}"
        }
        params = {
            "query": query,
            "page": page
        }
        try:
            response = requests.get(
                f"{self.BASE_URL}/host/search",
                headers=headers,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"ZoomEye search failed: {e}")
            return None


class FOFAIntegration(APIIntegration):
    """FOFA API integration"""
    
    BASE_URL = "https://fofa.info/api/v1"
    
    def search(self, query: str, page: int = 1) -> Optional[Dict]:
        """Search FOFA"""
        params = {
            "qbase64": self._encode_query(query),
            "page": page,
            "email": self.api_key  # FOFA uses email as identifier
        }
        try:
            response = requests.get(
                f"{self.BASE_URL}/search/all",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"FOFA search failed: {e}")
            return None
    
    @staticmethod
    def _encode_query(query: str) -> str:
        """Encode query to base64"""
        import base64
        return base64.b64encode(query.encode()).decode()


class DorkGeniusIntegration(APIIntegration):
    """DorkGenius API integration"""
    
    BASE_URL = "https://api.dorkgenius.com"
    
    def generate_dork(self, topic: str) -> Optional[Dict]:
        """Generate dork using DorkGenius"""
        headers = {"Authorization": f"Bearer {self.api_key}"}
        data = {"topic": topic}
        try:
            response = requests.post(
                f"{self.BASE_URL}/generate",
                json=data,
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"DorkGenius generation failed: {e}")
            return None


class DorkGPTIntegration(APIIntegration):
    """DorkGPT API integration"""
    
    BASE_URL = "https://api.dorkgpt.com"
    
    def generate_dork(self, description: str) -> Optional[Dict]:
        """Generate dork using DorkGPT"""
        headers = {"Authorization": f"Bearer {self.api_key}"}
        data = {"description": description}
        try:
            response = requests.post(
                f"{self.BASE_URL}/generate",
                json=data,
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"DorkGPT generation failed: {e}")
            return None


class GHDBIntegration:
    """Google Hacking Database (GHDB) integration"""
    
    BASE_URL = "https://www.exploit-db.com/google-hacking-database"
    
    def search_dorks(self, category: str) -> List[Dict]:
        """Search GHDB for dorks"""
        try:
            response = requests.get(
                f"{self.BASE_URL}?category={category}",
                timeout=10
            )
            response.raise_for_status()
            # Parse HTML to extract dorks
            return self._parse_dorks(response.text)
        except Exception as e:
            logger.error(f"GHDB search failed: {e}")
            return []
    
    @staticmethod
    def _parse_dorks(html: str) -> List[Dict]:
        """Parse dorks from HTML"""
        # Simple placeholder - in production, use BeautifulSoup
        return []


class SearchDorksIntegration(APIIntegration):
    """SearchDorks API integration"""
    
    BASE_URL = "https://api.searchdorks.com"
    
    def generate(self, keywords: List[str], engine: str = "google") -> Optional[Dict]:
        """Generate dorks for multiple search engines"""
        data = {
            "keywords": keywords,
            "engine": engine
        }
        headers = {"Authorization": f"Bearer {self.api_key}"}
        try:
            response = requests.post(
                f"{self.BASE_URL}/generate",
                json=data,
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"SearchDorks generation failed: {e}")
            return None


class APIManager:
    """Manage all API integrations"""
    
    def __init__(self, api_keys: Dict[str, str]):
        self.apis = {
            "shodan": ShodanIntegration(api_keys.get("shodan")),
            "censys": CensysIntegration(api_keys.get("censys")),
            "zoomeye": ZoomEyeIntegration(api_keys.get("zoomeye")),
            "fofa": FOFAIntegration(api_keys.get("fofa")),
            "dorkgenius": DorkGeniusIntegration(api_keys.get("dorkgenius")),
            "dorkgpt": DorkGPTIntegration(api_keys.get("dorkgpt")),
            "ghdb": GHDBIntegration(),
            "searchdorks": SearchDorksIntegration(api_keys.get("searchdorks"))
        }
    
    def get_api(self, name: str) -> Optional[APIIntegration]:
        """Get specific API integration"""
        return self.apis.get(name.lower())
    
    def search(self, engine: str, query: str) -> Optional[Dict]:
        """Search using specified engine"""
        api = self.get_api(engine)
        if not api:
            logger.error(f"API not found: {engine}")
            return None
        
        if hasattr(api, 'search'):
            return api.search(query)
        return None
