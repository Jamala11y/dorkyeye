#!/usr/bin/env python3
"""
Data Sources Guide - DorkEye OSINT Tool

Document Type: Data Sources Reference
Version: 1.0
Last Updated: 2026-06-17
"""

def display_guide():
    """Display the data sources guide"""
    
    guide_content = """
# Data Sources Guide - DorkEye OSINT Tool

**Document Type**: Data Sources Reference  
**Version**: 1.0  
**Last Updated**: 2026-06-17  

---

## Overview

This document provides comprehensive information about data sources integrated 
with DorkEye and how to effectively utilize them for OSINT operations.

---

## Search Engine Integration

### Google Search (Primary)

Integration Method: Web scraping with headers

Query Operators:
- site:domain.com          # Restrict to specific domain
- inurl:keyword            # Search URLs containing keyword
- intext:keyword           # Search page content
- intitle:keyword          # Search page titles
- filetype:pdf             # Restrict by file type
- cache:domain.com         # View cached version
- related:domain.com       # Find similar sites
- link:domain.com          # Find links to site

Advanced Operators:
- "exact phrase"           # Exact phrase search
- -excluded                # Exclude results
- keyword* OR alternative  # OR search
- (first|second|third)     # Grouped OR search

Example Dorks:
- intitle:"index of" "web.config" site:example.com filetype:xml
- inurl:"search.php?id=" "Welcome to"
- intitle:"login" OR intitle:"admin" site:example.com
- filetype:sql OR filetype:bak site:example.com
- intext:"password:" OR intext:"api_key:" site:example.com

### Other Search Engines

Bing Search:
- Less aggressive rate limiting
- Different indexing priorities
- Good for supplementary searches

DuckDuckGo:
- More permissive rate limits
- Privacy-focused
- API: https://duckduckgo.com/api?q={query}&format=json&no_html=1

---

## Third-Party APIs

### Shodan

Purpose: Search for internet-connected devices, services, and vulnerabilities

Query Examples:
- "Apache" country:US
- http.favicon.hash:-1640995522
- port:3389 country:US
- product:"MongoDB"
- "JIRA" OR "Atlassian"
- "elasticsearch" port:9200

Available Filters:
- country: Filter by country code
- city: Filter by city
- port: Filter by port number
- org: Filter by organization
- product: Filter by product name
- version: Filter by version
- ssl: SSL certificate search
- asn: Filter by ASN

Rate Limits:
- Free tier: 1 query/month
- Paid tier: 60 queries/month (small), 300/month (pro)

### Censys

Purpose: Certificate and internet device search

Query Examples:
- parsed.subject.common_name: "example.com"
- parsed.validity.end: [2020-01-01 TO 2025-12-31]
- parsed.self_signed: true
- parsed.issued: [2026-01-01 TO 2026-06-17]

Available Endpoints:
- Certificates (SSL/TLS information)
- IPv4 addresses (Service enumeration)
- IPv6 addresses (Service enumeration)
- Websites (HTTP response data)

### VirusTotal

Purpose: Malware and URL analysis

Features:
- URL reputation checking
- File hash analysis
- Domain analysis
- IP reputation
- WHOIS data

### Have I Been Pwned (HIBP)

Purpose: Check if credentials have been exposed in breaches

Features:
- Email breach checking
- Password compromise detection

### ZoomEye

Purpose: Web application fingerprinting and vulnerability detection

### FOFA (Chinese OSINT Engine)

Purpose: Web application asset search

Query Examples:
- port:"3306"
- title:"MySQL"

---

## Public Databases

### GitHub

Search Methods:
- filename:config password
- filename:.env api_key
- filename:credentials.json
- path:/.aws/credentials

Rate Limits:
- Unauthenticated: 10 requests/minute
- Authenticated: 60 requests/minute

### WHOIS

Purpose: Domain and IP registration information

### DNS Records

Purpose: Subdomain and DNS enumeration

Methods:
- DNS queries for record enumeration
- Subdomain brute forcing
- Certificate transparency logs

### Public Records

Available Data:
- Secretary of State databases
- Court records
- Property records
- License databases
- Public archives

---

## Data Processing Sources

### Web Page Analysis

Extract from web pages:
- Title and metadata
- Comments and hidden content
- Scripts and embedded data
- Forms and parameters
- Links and endpoints

### JavaScript Source Analysis

Extract from JavaScript:
- API endpoints
- Configuration values
- Hidden URLs
- Authentication patterns

### Metadata Extraction

Extract from files:
- PDF metadata
- Office document metadata
- Image EXIF data
- Document properties

---

## Rate Limiting Best Practices

### Rate Limiting Strategy

Implement intelligent rate limiting:
- Track requests per service
- Enforce API rate limits
- Implement exponential backoff
- Queue requests when needed

### Best Practices

REQUEST HANDLING:
- Use exponential backoff for retries
- Implement proper User-Agent headers
- Honor robots.txt and rate limits
- Cache results when appropriate
- Use session objects for persistence

ERROR HANDLING:
- Handle timeouts gracefully
- Log all failed requests
- Implement circuit breaker pattern
- Retry failed requests intelligently

DATA PRIVACY:
- Encrypt sensitive data in storage
- Limit data retention
- Securely dispose of data
- Mask PII in logs
- Use HTTPS for all requests

ETHICAL CONSIDERATIONS:
- Respect robots.txt
- Don't overload servers
- Honor terms of service
- Disclose security findings responsibly
- Obtain proper authorization

---

## Troubleshooting

Common Issues:

| Issue | Cause | Solution |
|-------|-------|----------|
| 403 Forbidden | Rate limit exceeded | Implement exponential backoff |
| No results | Poor query construction | Use different keywords/operators |
| API authentication failed | Invalid credentials | Verify API keys in config |
| Timeout errors | Slow network/server | Increase timeout, use proxy |
| Blocked by firewall | IP reputation | Use residential proxy if allowed |

---

**Last Updated**: 2026-06-17
"""
    
    print(guide_content)


if __name__ == "__main__":
    display_guide()
    input("\nPress Enter to exit...")
