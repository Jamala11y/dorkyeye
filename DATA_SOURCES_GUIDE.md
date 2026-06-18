# Data Sources Guide - DorkEye OSINT Tool

**Document Type**: Data Sources Reference  
**Version**: 1.0  
**Last Updated**: 2026-06-17  

---

## Overview

This document provides comprehensive information about data sources integrated with DorkEye and how to effectively utilize them for OSINT operations.

---

## Table of Contents

1. [Search Engine Integration](#search-engine-integration)
2. [Third-Party APIs](#third-party-apis)
3. [Public Databases](#public-databases)
4. [Social Media](#social-media)
5. [Data Processing Sources](#data-processing-sources)
6. [API Implementation Examples](#api-implementation-examples)
7. [Rate Limits & Best Practices](#rate-limits--best-practices)

---

## Search Engine Integration

### Google Search (Primary)

**Integration Method**: Web scraping with headers

**Query Operators**:
```
Basic Operators:
├─ site:domain.com          # Restrict to specific domain
├─ inurl:keyword            # Search URLs containing keyword
├─ intext:keyword           # Search page content
├─ intitle:keyword          # Search page titles
├─ filetype:pdf             # Restrict by file type
├─ cache:domain.com         # View cached version
├─ related:domain.com       # Find similar sites
└─ link:domain.com          # Find links to site

Advanced Operators:
├─ "exact phrase"           # Exact phrase search
├─ -excluded                # Exclude results
├─ keyword* OR alternative  # OR search
└─ (first|second|third)     # Grouped OR search
```

**Vulnerable Parameters to Target**:
```
Search Parameter Dorks:
├─ ?search=
├─ ?q=
├─ ?query=
├─ ?keyword=
├─ ?find=
├─ ?s=
├─ ?results=
└─ ?id=  (often injectable)
```

**Example Dorks**:
```
# Configuration file exposure
intitle:"index of" "web.config"
site:example.com filetype:xml

# SQL injection detection
inurl:"search.php?id=" "Welcome to"

# Admin panel discovery
intitle:"login" OR intitle:"admin" site:example.com

# Exposed database backups
filetype:sql OR filetype:bak site:example.com

# Exposed credentials
intext:"password:" OR intext:"api_key:" site:example.com

# Git repositories
site:github.com "example.com" credentials

# AWS bucket exposure
site:s3.amazonaws.com example.com

# Exposed documents
filetype:pdf OR filetype:docx "confidential" site:example.com
```

**Implementation**:
```python
def generate_google_dorks(domain):
    dorks = [
        f'intitle:"index of" site:{domain}',
        f'inurl:"admin" site:{domain}',
        f'filetype:sql OR filetype:bak site:{domain}',
        f'intext:"password" site:{domain}',
        f'inurl:"search.php?id=" site:{domain}'
    ]
    return dorks
```

### Bing Search

**Advantages**:
- Less aggressive rate limiting than Google
- Different indexing priorities
- Good for supplementary searches

**Unique Operators**:
```
domain:        # Same as Google's site:
url:           # URL searching
prefer:        # Preference modifier
language:      # Language filtering
```

### DuckDuckGo

**Advantages**:
- More permissive rate limits
- Privacy-focused
- Good for testing

**API Endpoint**:
```
https://duckduckgo.com/api?q={query}&format=json&no_html=1
```

---

## Third-Party APIs

### Shodan

**Purpose**: Search for internet-connected devices, services, and vulnerabilities

**Setup**:
```python
import shodan

api = shodan.Shodan('YOUR_API_KEY')

# Search for services
results = api.search('port:22 country:US')

# Get host information
host = api.host('8.8.8.8')
print(f"IP: {host['ip_str']}")
print(f"Organization: {host['org']}")
print(f"Services: {host['ports']}")
```

**Query Examples**:
```
# Find Apache servers in specific country
"Apache" country:US

# Search for exposed webcams
http.favicon.hash:-1640995522

# Find specific services
port:3389 country:US  # RDP servers

# MongoDB instances
product:"MongoDB"

# Exposed JIRA instances
"JIRA" OR "Atlassian"

# Elasticsearch clusters
"elasticsearch" port:9200
```

**Available Filters**:
```python
SHODAN_FILTERS = {
    'country': 'Filter by country code',
    'city': 'Filter by city',
    'port': 'Filter by port number',
    'org': 'Filter by organization',
    'product': 'Filter by product name',
    'version': 'Filter by version',
    'ssl': 'SSL certificate search',
    'asn': 'Filter by ASN'
}
```

**Rate Limits**:
- Free tier: 1 query/month
- Paid tier: 60 queries/month (small), 300/month (pro)

### Censys

**Purpose**: Certificate and internet device search

**Setup**:
```python
from censys.search import CensysIPs, CensysCertificates

ips = CensysIPs("YOUR_API_ID", "YOUR_API_SECRET")
certs = CensysCertificates("YOUR_API_ID", "YOUR_API_SECRET")

# Search for IPs
for ip in ips.search("services.http.response.status_code: 200"):
    print(ip)

# Search for certificates
for cert in certs.search("parsed.subject.common_name: example.com"):
    print(cert)
```

**Query Examples**:
```
# Find servers by certificate
parsed.subject.common_name: "example.com"

# Find expired certificates
parsed.validity.end: [2020-01-01 TO 2025-12-31]

# Find self-signed certificates
parsed.self_signed: true

# Find certificates issued recently
parsed.issued: [2026-01-01 TO 2026-06-17]
```

**Available Endpoints**:
- Certificates (SSL/TLS information)
- IPv4 addresses (Service enumeration)
- IPv6 addresses (Service enumeration)
- Websites (HTTP response data)

### VirusTotal

**Purpose**: Malware and URL analysis

**Setup**:
```python
import requests

API_KEY = 'YOUR_API_KEY'

def scan_url(url):
    files = {'file': ('report.txt', url)}
    response = requests.post(
        'https://www.virustotal.com/api/v3/urls',
        headers={'x-apikey': API_KEY},
        data={'url': url}
    )
    return response.json()

def get_url_report(url_id):
    response = requests.get(
        f'https://www.virustotal.com/api/v3/urls/{url_id}',
        headers={'x-apikey': API_KEY}
    )
    return response.json()
```

**Features**:
- URL reputation checking
- File hash analysis
- Domain analysis
- IP reputation
- WHOIS data

### Have I Been Pwned (HIBP)

**Purpose**: Check if credentials have been exposed in breaches

**Setup**:
```python
import requests

def check_breach(email):
    url = 'https://haveibeenpwned.com/api/v3/breachedaccount'
    params = {'account': email}
    headers = {'User-Agent': 'DorkEye'}
    
    response = requests.get(url, params=params, headers=headers)
    return response.json()

def check_password(password):
    import hashlib
    sha1_hash = hashlib.sha1(password.encode()).hexdigest()
    
    url = f'https://api.pwnedpasswords.com/range/{sha1_hash[:5]}'
    response = requests.get(url)
    
    # Check if password appears in breaches
    for line in response.text.splitlines():
        hash_suffix, count = line.split(':')
        if hash_suffix == sha1_hash[5:].upper():
            return True, count
    
    return False, 0
```

### ZoomEye

**Purpose**: Web application fingerprinting and vulnerability detection

**Setup**:
```python
import requests

def zoomeye_search(query, api_key):
    headers = {'Authorization': f'JWT {api_key}'}
    
    response = requests.get(
        'https://api.zoomeye.org/host/search',
        params={'query': query},
        headers=headers
    )
    
    return response.json()

# Example searches
zoomeye_search('port:8080 country:US', api_key)
zoomeye_search('Apache/2.4', api_key)
```

### FOFA (Chinese OSINT Engine)

**Purpose**: Web application asset search

**Setup**:
```python
import requests

def fofa_search(query, email, api_key):
    url = 'https://fofa.info/api/v1/search'
    params = {
        'email': email,
        'key': api_key,
        'qbase64': encode_query(query),
        'size': 100
    }
    
    response = requests.get(url, params=params)
    return response.json()

def encode_query(query):
    import base64
    return base64.b64encode(query.encode()).decode()

# Example searches
fofa_search('port:"3306"', email, api_key)
fofa_search('title:"MySQL"', email, api_key)
```

---

## Public Databases

### GitHub

**Search Methods**:
```python
def search_github(query, api_token=None):
    headers = {}
    if api_token:
        headers['Authorization'] = f'token {api_token}'
    
    response = requests.get(
        'https://api.github.com/search/repositories',
        params={'q': query},
        headers=headers
    )
    return response.json()

# Search for exposed credentials
search_github('filename:config password')
search_github('filename:.env api_key')
search_github('filename:credentials.json')
search_github('path:/.aws/credentials')
```

**Rate Limits**:
- Unauthenticated: 10 requests/minute
- Authenticated: 60 requests/minute

### WHOIS

**Purpose**: Domain and IP registration information

```python
import whois

# Domain WHOIS
domain_info = whois.whois('example.com')
print(domain_info.creation_date)
print(domain_info.name_servers)

# IP WHOIS
ip_info = whois.whois('8.8.8.8')
```

### DNS Records

**Purpose**: Subdomain and DNS enumeration

```python
import dns.resolver

# DNS queries
results = dns.resolver.resolve('example.com', 'A')
for result in results:
    print(result)

# Subdomain enumeration (basic)
subdomains = ['www', 'mail', 'ftp', 'admin', 'api']
for sub in subdomains:
    try:
        answers = dns.resolver.resolve(f'{sub}.example.com', 'A')
        print(f"Found: {sub}.example.com -> {answers[0]}")
    except:
        pass
```

### Public Records

```python
# Business registration (varies by jurisdiction)
# - Secretary of State databases
# - Court records
# - Property records
# - License databases
# - Public archives
```

---

## Social Media

### Twitter API

**Purpose**: Social media intelligence gathering

```python
import tweepy

auth = tweepy.OAuthHandler(
    CONSUMER_KEY,
    CONSUMER_SECRET
)
auth.set_access_token(
    ACCESS_TOKEN,
    ACCESS_TOKEN_SECRET
)

api = tweepy.API(auth)

# Search tweets
tweets = api.search_tweets(q="example.com", count=100)

# Get user info
user = api.get_user(screen_name="username")
print(f"Followers: {user.followers_count}")
print(f"Bio: {user.description}")
```

### LinkedIn

**Note**: LinkedIn's terms of service restrict automated scraping. Use official APIs only.

```python
# LinkedIn official API
# Limited to specific endpoints
# - User profiles (with permission)
# - Company pages
# - Jobs
```

---

## Data Processing Sources

### Web Page Analysis

```python
def analyze_webpage(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    analysis = {
        'title': soup.title.string if soup.title else None,
        'meta_tags': [tag.get('content') for tag in soup.find_all('meta')],
        'comments': soup.find_all(string=lambda text: isinstance(text, Comment)),
        'scripts': [script.get('src') for script in soup.find_all('script')],
        'forms': soup.find_all('form'),
        'links': [link.get('href') for link in soup.find_all('a')]
    }
    
    return analysis
```

### JavaScript Source Analysis

```python
def extract_endpoints(javascript_content):
    # Find API endpoints in JS
    import re
    
    patterns = [
        r'["\']\/api\/[^"\']*["\']',
        r'["\']https?:\/\/[^"\']+["\']',
        r'["\']\/v\d+\/[^"\']*["\']'
    ]
    
    endpoints = []
    for pattern in patterns:
        endpoints.extend(re.findall(pattern, javascript_content))
    
    return list(set(endpoints))
```

### Metadata Extraction

```python
def extract_metadata(file_path):
    """Extract metadata from files (PDF, Office docs, images)"""
    
    from PIL import Image
    from PIL.ExifTags import TAGS
    import PyPDF2
    
    # Images
    image = Image.open(file_path)
    exif_data = image._getexif()
    
    # PDFs
    pdf_file = open(file_path, 'rb')
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    metadata = pdf_reader.metadata
```

---

## API Implementation Examples

### Complete Integration Example

```python
class DataSourceIntegrator:
    """Unified interface for multiple data sources"""
    
    def __init__(self, config):
        self.shodan_api = shodan.Shodan(config['shodan_key'])
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'DorkEye OSINT Tool'
        })
    
    def search_multiple_sources(self, query, domain):
        results = {
            'google_dorks': self.generate_dorks(query),
            'shodan': self.search_shodan(query),
            'github': self.search_github(query),
            'virustotal': self.check_virustotal(domain),
            'dns': self.enumerate_dns(domain)
        }
        return results
    
    def search_shodan(self, query):
        try:
            return self.shodan_api.search(query)
        except Exception as e:
            logger.error(f"Shodan search failed: {e}")
            return []
    
    def search_github(self, query):
        response = self.session.get(
            'https://api.github.com/search/repositories',
            params={'q': query, 'sort': 'stars'}
        )
        return response.json().get('items', [])
    
    def check_virustotal(self, indicator):
        # Implementation
        pass
    
    def enumerate_dns(self, domain):
        # Implementation
        pass
```

---

## Rate Limits & Best Practices

### Rate Limiting Strategy

```python
class RateLimitManager:
    """Manage API rate limits intelligently"""
    
    LIMITS = {
        'shodan': {'calls': 60, 'period': 60},  # per minute
        'google': {'calls': 100, 'period': 60},
        'github': {'calls': 60, 'period': 60},
        'censys': {'calls': 120, 'period': 60}
    }
    
    def __init__(self):
        self.request_times = {}
    
    def wait_if_needed(self, service):
        limit = self.LIMITS.get(service)
        if not limit:
            return
        
        service_times = self.request_times.get(service, [])
        
        # Remove old requests outside the period
        current_time = time.time()
        service_times = [
            t for t in service_times
            if current_time - t < limit['period']
        ]
        
        # Check if we've hit the limit
        if len(service_times) >= limit['calls']:
            wait_time = limit['period'] - (current_time - service_times[0])
            if wait_time > 0:
                logger.info(f"Rate limit reached. Waiting {wait_time}s")
                time.sleep(wait_time)
        
        self.request_times[service] = service_times + [current_time]
```

### Best Practices

```
1. REQUEST HANDLING
   ✓ Use exponential backoff for retries
   ✓ Implement proper User-Agent headers
   ✓ Honor robots.txt and rate limits
   ✓ Cache results when appropriate
   ✓ Use session objects for persistence

2. ERROR HANDLING
   ✓ Handle timeouts gracefully
   ✓ Log all failed requests
   ✓ Implement circuit breaker pattern
   ✓ Retry failed requests intelligently
   ✓ Alert on suspicious blocks

3. DATA PRIVACY
   ✓ Encrypt sensitive data in storage
   ✓ Limit data retention
   ✓ Securely dispose of data
   ✓ Mask PII in logs
   ✓ Use HTTPS for all requests

4. ETHICAL CONSIDERATIONS
   ✓ Respect robots.txt
   ✓ Don't overload servers
   ✓ Honor terms of service
   ✓ Disclose security findings responsibly
   ✓ Obtain proper authorization
```

---

## Troubleshooting

### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| 403 Forbidden | Rate limit exceeded | Implement exponential backoff |
| No results | Poor query construction | Use different keywords/operators |
| API authentication failed | Invalid credentials | Verify API keys in config |
| Timeout errors | Slow network/server | Increase timeout, use proxy |
| Blocked by firewall | IP reputation | Use residential proxy if allowed |

---

**Last Updated**: 2026-06-17
