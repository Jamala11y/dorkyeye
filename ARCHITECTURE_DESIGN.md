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

### 1. Collection Module (`dork_generator.py`, `api_integrations.py`, `scanner.py`)

**Responsibilities:**
- Generate search queries
- Interface with external APIs
- Fetch and retrieve data
- Perform initial validation

**Key Classes:**
```python
class DorkGenerator:
    def generate_basic_dork(keywords, filetype, site)
    def generate_sqli_dork(domain)
    def generate_config_dork(domain)
    def generate_backup_dork(domain)
    def generate_credential_dork(site)

class APIIntegrations:
    def search_shodan(query, filters)
    def search_censys(query, fields)
    def search_virustotal(indicator)
    def search_haveibeenpwned(email)

class SecurityScanner:
    def scan_sqli(content, url)
    def scan_xss(content, url)
    def scan_credentials(content, url)
    def scan_csrf(content, url)
    def scan_path_traversal(content, url)
```

**Data Input:**
- User queries/keywords
- Configuration settings
- API credentials
- URL targets

**Data Output:**
- Raw search results
- API responses
- Vulnerability patterns
- Scanner findings

### 2. Analysis Module (`analyzer.py`)

**Responsibilities:**
- Process collected data
- Run specialized agents
- Aggregate findings
- Generate intelligence

**Multi-Agent Pipeline:**

```
Input Data
    ↓
┌─────────────────────────────────────┐
│   Multi-Agent Analyzer              │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ SQLi Detection Agent         │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ XSS Detection Agent          │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ Secrets Detection Agent      │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ CSRF Detection Agent         │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ Path Traversal Agent         │   │
│  └──────────────────────────────┘   │
│                                     │
│  ┌──────────────────────────────┐   │
│  │ Result Aggregator            │   │
│  └──────────────────────────────┘   │
└─────────────────────────────────────┘
    ↓
Aggregated Results
```

**Agent Architecture:**
```python
class Agent(ABC):
    @abstractmethod
    def analyze(self, data: Dict) -> Dict:
        """Analyze data and return findings"""
        pass

class SpecializedAgent(Agent):
    def analyze(self, data: Dict) -> Dict:
        """
        Input:
            {
                "content": str,
                "url": str,
                "metadata": Dict
            }
        Output:
            {
                "agent": str,
                "findings": List[Finding],
                "count": int,
                "summary": Dict
            }
        """
        pass
```

### 3. Reporting Module (`report_generator.py`)

**Responsibilities:**
- Format results
- Generate reports
- Apply filters
- Export data

**Output Formats:**
- HTML (interactive visualizations)
- JSON (machine-readable)
- CSV (spreadsheet compatible)
- PDF (portable)

**Report Structure:**
```json
{
    "metadata": {
        "title": "OSINT Report",
        "timestamp": "2026-06-17T10:30:00Z",
        "duration": "45s",
        "total_findings": 23
    },
    "summary": {
        "by_severity": {
            "CRITICAL": 3,
            "HIGH": 5,
            "MEDIUM": 12,
            "LOW": 3
        },
        "by_type": {
            "SQL Injection": 3,
            "Secrets": 8,
            "XSS": 5,
            ...
        }
    },
    "findings": [
        {
            "id": "f001",
            "type": "SQL Injection",
            "severity": "CRITICAL",
            "source": "https://example.com/search.php",
            "parameter": "id",
            "pattern": "' OR '1'='1",
            "timestamp": "2026-06-17T10:25:00Z",
            "recommendations": [...]
        },
        ...
    ],
    "timeline": [...],
    "statistics": {...}
}
```

### 4. Configuration Module (`config_manager.py`)

**Responsibilities:**
- Manage application settings
- Store API credentials
- Persist user preferences
- Validate configurations

**Configuration Structure:**
```json
{
    "search_engines": {
        "google": {
            "enabled": true,
            "timeout": 10,
            "max_results": 100,
            "delay": 1
        }
    },
    "api_integrations": {
        "shodan": {
            "enabled": true,
            "api_key": "***",
            "timeout": 15,
            "max_results": 100
        }
    },
    "analysis_modules": {
        "sqli": true,
        "xss": true,
        "secrets": true,
        "csrf": true,
        "path_traversal": true
    },
    "output": {
        "format": "html",
        "save_path": "./reports/",
        "filters": {}
    }
}
```

### 5. User Interface Module (`wizard.py`, `main.py`)

**Responsibilities:**
- User interaction
- Input validation
- Output presentation
- Command execution

**UI Components:**
- Interactive CLI wizard
- Command-line argument parsing
- Progress indicators
- Result visualization

---

## Data Flow Diagrams

### Main Data Flow

```
User Input
    │
    ├─► Configuration Setup (wizard.py)
    │        │
    │        └─► Config Storage
    │
    ├─► Query Input
    │        │
    ├─► Dork Generation
    │        │
    ├─► Data Collection
    │   ├─► Search Engines
    │   ├─► APIs (Shodan, Censys)
    │   └─► Direct Scanning
    │        │
    │        └─► Raw Data Store
    │
    ├─► Data Processing
    │   ├─► Normalization
    │   ├─► Deduplication
    │   └─► Classification
    │
    ├─► Analysis Pipeline
    │   ├─► Agent 1: SQLi Detection
    │   ├─► Agent 2: XSS Detection
    │   ├─► Agent 3: Secrets Detection
    │   ├─► Agent 4: CSRF Detection
    │   └─► Agent 5: Path Traversal
    │        │
    │        └─► Aggregated Findings
    │
    ├─► Report Generation
    │   ├─► HTML Report
    │   ├─► JSON Export
    │   └─► CSV Export
    │
    └─► Output Delivery
        ├─► File Storage
        ├─► Display to User
        └─► Archive
```

### API Integration Flow

```
DorkEye System
    │
    ├─► API Manager
    │   ├─► Shodan
    │   │   ├─ Authenticate (API Key)
    │   │   ├─ Build Query
    │   │   ├─ Execute Request
    │   │   ├─ Handle Rate Limiting
    │   │   └─ Return Results
    │   │
    │   ├─► Censys
    │   │   └─ Similar Flow
    │   │
    │   ├─► VirusTotal
    │   │   └─ Similar Flow
    │   │
    │   └─► Have I Been Pwned
    │       └─ Similar Flow
    │
    └─► Result Aggregation
```

### Agent Analysis Flow

```
Raw Data Input
    │
    ├─► Data Preparation
    │   ├─ Normalization
    │   ├─ Encoding Detection
    │   └─ Format Standardization
    │
    ├─► Agent Pool Execution (Parallel)
    │   ├─► Agent 1
    │   │   └─ Pattern Analysis
    │   │
    │   ├─► Agent 2
    │   │   └─ Pattern Analysis
    │   │
    │   ├─► Agent 3
    │   │   └─ Pattern Analysis
    │   │
    │   └─► Agent N
    │       └─ Pattern Analysis
    │
    ├─► Result Aggregation
    │   ├─ Deduplication
    │   ├─ Severity Assignment
    │   └─ Confidence Scoring
    │
    └─► Output Generation
```

---

## Module Specifications

### DorkGenerator Module

**File**: `dork_generator.py`

**Public Methods:**

```python
def generate_basic_dork(
    keywords: List[str],
    filetype: Optional[str] = None,
    site: Optional[str] = None,
    operator: str = "AND"
) -> str:
    """
    Generate basic Google dork query.
    
    Args:
        keywords: List of search keywords
        filetype: Optional file extension filter
        site: Optional domain restriction
        operator: Logical operator (AND, OR, NOT)
    
    Returns:
        str: Formatted dork query
    
    Example:
        >>> gen = DorkGenerator()
        >>> dork = gen.generate_basic_dork(
        ...     keywords=["admin", "login"],
        ...     site="example.com"
        ... )
        >>> print(dork)
        "admin" "login" site:example.com
    """
```

**Pattern Templates:**

```python
PATTERNS = {
    "filetype": "filetype:{ext}",
    "inurl": "inurl:{keyword}",
    "intext": "intext:{keyword}",
    "intitle": "intitle:{keyword}",
    "site": "site:{domain}",
    "cache": "cache:{domain}",
    "related": "related:{domain}",
}

# Generates queries like:
# "password reset" site:example.com filetype:pdf
# intitle:"admin panel" inurl:"login"
# cache:github.com intext:"api_key"
```

---

## API Design

### REST-like Internal API

```python
# Dork Generator API
GET /api/dorks/generate
    Parameters:
        keywords: str[]
        filetype: str (optional)
        site: str (optional)
    Returns:
        {"dorks": str[], "count": int}

# Analyzer API
POST /api/analysis/run
    Body:
        {
            "content": str,
            "url": str,
            "agents": str[] (optional)
        }
    Returns:
        {
            "findings": Finding[],
            "summary": Summary,
            "timestamp": datetime
        }

# Report API
POST /api/reports/generate
    Body:
        {
            "title": str,
            "data": Analysis,
            "format": str,
            "filters": dict (optional)
        }
    Returns:
        {"filepath": str, "size": int}

# Configuration API
GET /api/config
    Returns: Config

PUT /api/config
    Body: Config
    Returns: Config (validated)

GET /api/config/{key}
    Returns: Value
```

---

## Database Schema

### Optional: PostgreSQL Schema

```sql
-- Findings table
CREATE TABLE findings (
    id SERIAL PRIMARY KEY,
    type VARCHAR(100) NOT NULL,
    severity ENUM('CRITICAL', 'HIGH', 'MEDIUM', 'LOW'),
    source_url TEXT,
    pattern TEXT,
    description TEXT,
    found_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    report_id INTEGER REFERENCES reports(id)
);

-- Reports table
CREATE TABLE reports (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    format VARCHAR(50),
    filepath TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    findings_count INTEGER,
    summary JSONB
);

-- Scans table
CREATE TABLE scans (
    id SERIAL PRIMARY KEY,
    query TEXT,
    query_type VARCHAR(50),
    source VARCHAR(50),
    results_count INTEGER,
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Credentials table (encrypted)
CREATE TABLE api_credentials (
    id SERIAL PRIMARY KEY,
    service VARCHAR(50) UNIQUE,
    encrypted_key TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP
);
```

---

## Security Architecture

### Encryption Strategy

```
Sensitive Data:
├─ API Keys
│  ├─ Encryption: AES-256-GCM
│  ├─ Storage: Encrypted in config file
│  └─ Access: Only when needed
│
├─ Credentials
│  ├─ Encryption: AES-256-GCM
│  ├─ Storage: Credentials table (DB)
│  └─ Masking: Output obfuscation
│
└─ Reports
   ├─ Access Control: File permissions
   ├─ Storage: Encrypted directories
   └─ Transmission: HTTPS only
```

### Authentication & Authorization

```
API Integration:
├─ Shodan
│  └─ API Key based authentication
│
├─ Censys
│  ├─ API Key
│  └─ Email verification
│
├─ VirusTotal
│  └─ API Key based authentication
│
└─ GitHub
   └─ OAuth2 token (optional)
```

### Input Validation

```python
@dataclass
class ValidationRules:
    """Define validation rules for inputs"""
    
    keywords_max_length: int = 500
    url_pattern: str = r'^https?://'
    api_key_min_length: int = 10
    max_api_calls_per_minute: int = 60
    allowed_file_types: List[str] = [
        'pdf', 'doc', 'sql', 'bak', 'config'
    ]
```

---

## Performance Architecture

### Caching Strategy

```python
class CacheManager:
    """
    Multi-level caching for performance
    """
    
    # Level 1: Memory cache (fast)
    in_memory_cache = {}  # TTL: 1 hour
    
    # Level 2: Disk cache (persistent)
    disk_cache = {}  # TTL: 24 hours
    
    # Level 3: Database cache (long-term)
    db_cache = {}  # TTL: 7 days
    
    def cache_key(self, endpoint, params):
        return hashlib.md5(
            f"{endpoint}:{json.dumps(params)}".encode()
        ).hexdigest()
```

### Parallel Processing

```python
class ParallelAnalyzer:
    """Run multiple agents in parallel"""
    
    def analyze_parallel(self, data, agents):
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = {
                executor.submit(agent.analyze, data): agent
                for agent in agents
            }
            
            results = []
            for future in as_completed(futures):
                results.append(future.result())
            
            return self.aggregate(results)
```

### Rate Limiting

```python
class RateLimiter:
    """Enforce API rate limits"""
    
    # Per-service rate limits
    LIMITS = {
        'shodan': 60,      # 60 requests per minute
        'censys': 120,     # 120 requests per minute
        'google': 100,     # 100 requests per minute
    }
    
    def check_limit(self, service):
        """Check if request allowed"""
        current = self.get_current_count(service)
        limit = self.LIMITS.get(service, 60)
        
        if current >= limit:
            wait_time = self.calculate_wait(service)
            raise RateLimitException(
                f"Rate limit exceeded. Wait {wait_time}s"
            )
```

---

## Scalability Design

### Horizontal Scaling

```
Load Balancer
    │
    ├─► DorkEye Instance 1
    ├─► DorkEye Instance 2
    ├─► DorkEye Instance 3
    └─► DorkEye Instance N
         │
         └─► Shared Database
         └─► Shared Cache (Redis)
```

### Queue-Based Processing

```python
class TaskQueue:
    """Async task processing"""
    
    def queue_analysis(self, task):
        self.queue.put(task)
    
    def process_queue(self):
        while not self.queue.empty():
            task = self.queue.get()
            result = self.analyzer.analyze(task)
            self.store_result(result)
```

### Database Optimization

```sql
-- Indexes for performance
CREATE INDEX idx_findings_type ON findings(type);
CREATE INDEX idx_findings_severity ON findings(severity);
CREATE INDEX idx_findings_timestamp ON findings(found_at);
CREATE INDEX idx_reports_created ON reports(created_at);
```

---

## Deployment Architecture

### Container Architecture

```
Docker Container Registry
    └─► dorkeye:1.0.0
        ├─ Python 3.10
        ├─ Dependencies
        ├─ Application code
        ├─ Configuration (env-based)
        └─ Entry point: python -m dorkeye

Docker Compose Stack:
├─ dorkeye-api (main application)
├─ postgresql (data store)
├─ redis (cache)
└─ nginx (reverse proxy) - optional
```

### Kubernetes Deployment (Optional)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: dorkeye-deployment
spec:
  replicas: 3
  selector:
    matchLabels:
      app: dorkeye
  template:
    metadata:
      labels:
        app: dorkeye
    spec:
      containers:
      - name: dorkeye
        image: dorkeye:1.0.0
        ports:
        - containerPort: 5000
        env:
        - name: API_KEYS
          valueFrom:
            secretKeyRef:
              name: dorkeye-secrets
              key: api-keys
```

---

## Version History

| Version | Component Updates |
|---------|-------------------|
| 1.0.0 | Initial architecture |
| 1.1.0 | Database integration |
| 2.0.0 | Distributed processing |

---

**Last Updated**: 2026-06-17
