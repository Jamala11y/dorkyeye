#!/usr/bin/env python3
"""
DorkEye Architecture Design Document

Document Type: Technical Architecture Specification
Version: 1.0
Last Updated: 2026-06-17
"""

def display_architecture():
    """Display the full architecture design documentation"""
    
    architecture_content = """
# DorkEye Architecture Design Document

**Document Type**: Technical Architecture Specification  
**Version**: 1.0  
**Last Updated**: 2026-06-17  

---

## Table of Contents

1. [System Components](#system-components)
2. [Data Flow Diagrams](#data-flow-diagrams)
3. [Module Specifications](#module-specifications)
4. [API Design](#api-design)
5. [Database Schema](#database-schema)
6. [Security Architecture](#security-architecture)
7. [Performance Architecture](#performance-architecture)
8. [Scalability Design](#scalability-design)

---

## System Components

### 1. Collection Module (dork_generator.py, api_integrations.py, scanner.py)

Key Classes:
- DorkGenerator: Generates search queries
- APIIntegrations: Interfaces with external APIs
- SecurityScanner: Performs security scanning

### 2. Analysis Module (analyzer.py)

Responsibilities:
- Process collected data
- Run specialized agents
- Aggregate findings
- Generate intelligence

Multi-Agent Pipeline:
- SQLi Detection Agent
- XSS Detection Agent
- Secrets Detection Agent
- CSRF Detection Agent
- Path Traversal Agent
- Result Aggregator

### 3. Reporting Module (report_generator.py)

Responsibilities:
- Format results
- Generate reports
- Apply filters
- Export data

Output Formats:
- HTML (interactive visualizations)
- JSON (machine-readable)
- CSV (spreadsheet compatible)
- PDF (portable)

### 4. Configuration Module (config_manager.py)

Responsibilities:
- Manage application settings
- Store API credentials
- Persist user preferences
- Validate configurations

### 5. User Interface Module (wizard.py, main.py)

Responsibilities:
- User interaction
- Input validation
- Output presentation
- Command execution

---

## Data Flow Architecture

The system processes data through a multi-stage pipeline:

1. User Input
2. Configuration Setup
3. Query Input and Dork Generation
4. Data Collection (Search Engines, APIs, Direct Scanning)
5. Data Processing (Normalization, Deduplication, Classification)
6. Analysis Pipeline (Multi-agent processing)
7. Report Generation
8. Output Delivery

---

## Module Specifications

### DorkGenerator Module

Public Methods:
- generate_basic_dork(): Generate basic Google dork query
- generate_sqli_dork(): Generate SQL injection detection dork
- generate_config_dork(): Generate configuration file discovery dork
- generate_backup_dork(): Generate backup file discovery dork
- generate_credential_dork(): Generate credential exposure dork

### Analyzer Module

MultiAgentAnalyzer orchestrates specialized detection agents:
- Each agent focuses on specific vulnerability patterns
- Agents run in parallel for efficiency
- Results are aggregated and deduplicated

### Report Generator Module

ReportGenerator creates formatted reports:
- HTML reports with interactive interfaces
- JSON export for data processing
- Filtering by severity and type
- Customizable output directory

---

## Performance Architecture

### Caching Strategy

Multi-level caching for performance:
- Level 1: Memory cache (TTL: 1 hour)
- Level 2: Disk cache (TTL: 24 hours)
- Level 3: Database cache (TTL: 7 days)

### Parallel Processing

ParallelAnalyzer runs multiple agents in parallel using ThreadPoolExecutor:
- Efficient resource utilization
- Reduced processing time
- Thread-safe result aggregation

### Rate Limiting

RateLimiter enforces API rate limits:
- Per-service rate limits
- Intelligent backoff strategies
- Request queuing

---

## Scalability Design

### Horizontal Scaling

Load Balancer distributes requests across instances:
- Multiple DorkEye instances
- Shared Database
- Shared Cache (Redis)

### Queue-Based Processing

TaskQueue enables async processing:
- Queued analysis tasks
- Background workers
- Result persistence

### Database Optimization

Strategic indexes for performance:
- Indexes on findings by type, severity, timestamp
- Indexes on reports by creation date
- Query optimization

---

## Security Architecture

### Encryption Strategy

Sensitive Data Protection:
- API Keys: AES-256-GCM encryption
- Credentials: Encrypted storage
- Reports: File permission controls

### Input Validation

Comprehensive validation rules:
- Keywords max length: 500
- API key minimum length: 10
- File type whitelisting
- URL pattern validation

### Authentication & Authorization

Service-specific authentication:
- Shodan: API Key authentication
- Censys: API Key + Email verification
- VirusTotal: API Key authentication
- GitHub: OAuth2 token support

---

## Deployment Architecture

### Container Architecture

Docker Container with:
- Python 3.10
- Dependencies
- Application code
- Configuration (env-based)
- Entry point: python -m dorkeye

### Docker Compose Stack

Services:
- dorkeye-api (main application)
- postgresql (data store)
- redis (cache)
- nginx (reverse proxy) - optional

---

## API Design

REST-like Internal API:

GET /api/dorks/generate
  Parameters: keywords, filetype, site
  Returns: {"dorks": str[], "count": int}

POST /api/analysis/run
  Body: {"content": str, "url": str, "agents": str[]}
  Returns: {"findings": Finding[], "summary": Summary}

POST /api/reports/generate
  Body: {"title": str, "data": Analysis, "format": str}
  Returns: {"filepath": str, "size": int}

GET /api/config
  Returns: Current configuration

PUT /api/config
  Body: Updated configuration
  Returns: Validated configuration

---

## Database Schema (Optional PostgreSQL)

Tables:
- findings: Discovered vulnerabilities
- reports: Generated reports
- scans: Scan history
- api_credentials: Encrypted API keys

---

**Last Updated**: 2026-06-17
"""
    
    print(architecture_content)


if __name__ == "__main__":
    display_architecture()
    input("\nPress Enter to exit...")
