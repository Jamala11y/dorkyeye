# Legal & Ethical Guidelines - DorkEye OSINT Tool

**Document Type**: Legal & Ethical Framework  
**Version**: 1.0  
**Last Updated**: 2026-06-17  

---

## Table of Contents

1. [Legal Framework](#legal-framework)
2. [Ethical Guidelines](#ethical-guidelines)
3. [Compliance Requirements](#compliance-requirements)
4. [Responsible Disclosure](#responsible-disclosure)
5. [Acceptable Use Policy](#acceptable-use-policy)
6. [Risk Management](#risk-management)
7. [License & Terms](#license--terms)

---

## Legal Framework

### Applicable Laws

DorkEye users must comply with all applicable laws in their jurisdiction:

#### **United States**
```
Key Statutes:
├─ Computer Fraud and Abuse Act (CFAA)
│  ├─ Prohibits unauthorized access to computer systems
│  ├─ Penalties: Up to 10 years imprisonment
│  └─ Civil penalties: Up to $300,000
│
├─ Digital Millennium Copyright Act (DMCA)
│  ├─ Prohibits circumventing security measures
│  └─ Penalties: Up to 5 years imprisonment
│
├─ Electronic Communications Privacy Act (ECPA)
│  ├─ Protects electronic communications privacy
│  └─ Penalties: Up to 5 years imprisonment + fines
│
├─ State Wiretapping Laws
│  ├─ Many states require two-party consent
│  └─ Violations: Criminal and civil penalties
│
├─ Fair Credit Reporting Act (FCRA)
│  ├─ Regulates use of personal information
│  └─ Applies to hiring, lending decisions
│
└─ State Computer Fraud Laws
   ├─ Additional state-level prohibitions
   └─ Often mirror CFAA language
```

#### **European Union**
```
Key Regulations:
├─ General Data Protection Regulation (GDPR)
│  ├─ Applies to all EU residents' data
│  ├─ Fines: Up to €20M or 4% of revenue
│  └─ Requirements:
│     ├─ Lawful basis for processing
│     ├─ Data subject rights
│     ├─ Privacy by design
│     └─ Data breach notification
│
├─ ePrivacy Directive
│  ├─ Protects electronic communications
│  ├─ Requires consent for monitoring
│  └─ Penalties: National law varies
│
├─ Computer Misuse Directive
│  ├─ Illegal system access
│  ├─ Interference with data
│  └─ Penalties: Up to 2 years imprisonment
│
└─ Network and Information Systems (NIS) Directive
   ├─ Critical infrastructure protection
   └─ Security requirements
```

#### **Canada**
```
Key Statutes:
├─ Criminal Code § 342, 361, 430
│  ├─ Computer fraud and abuse provisions
│  └─ Penalties: Up to 10 years imprisonment
│
├─ Personal Information Protection and Electronic Documents Act (PIPEDA)
│  ├─ Privacy and data protection law
│  └─ Fines: Up to $10,000 CAD
│
└─ Private Sector Organizations
   ├─ Regulated under PIPEDA
   └─ Notification requirements for breaches
```

#### **Other Jurisdictions**
```
Australia: Computer Crimes Act & Privacy Act
Brazil: LGPD (Lei Geral de Proteção de Dados)
India: Information Technology Act 2000
Japan: Personal Information Protection Law
Singapore: Personal Data Protection Act
Switzerland: Federal Data Protection Act
```

### Key Legal Concepts

#### **Authorization**
```
Definition: Express or implied permission to access/monitor systems

Types:
├─ Express Written Authorization
│  └─ Explicit written consent from system owner
│
├─ Implied Authorization
│  ├─ Active network operation permitted by owner
│  └─ Note: Implied authorization is limited and specific
│
├─ Scope Creep
│  ├─ Going beyond authorized scope
│  └─ Illegal even with initial authorization
│
└─ "Jailbroken" Assumptions
   ├─ Do NOT assume authorization by default
   ├─ Must have explicit documentation
   └─ Written scope is legally stronger
```

#### **Computer Access**
```
Legal vs Illegal Access:

LEGAL:
✓ Authorized testing with written permission
✓ Using publicly available information
✓ Testing systems you own
✓ Bug bounty programs (within scope)
✓ Authorized security research
✓ Public OSINT (publicly available data)

ILLEGAL:
✗ Unauthorized system access
✗ Exceeding authorized scope
✗ Data exfiltration without permission
✗ Violating Terms of Service (often criminalized)
✗ Testing third-party systems without authorization
✗ Privacy law violations (GDPR, CCPA, etc.)
✗ Stalking or harassment
```

#### **Data Protection**
```
Jurisdictional Requirements:

GDPR (EU):
├─ Lawful basis required for processing
├─ Data subject rights:
│  ├─ Right to access
│  ├─ Right to erasure ("right to be forgotten")
│  ├─ Right to rectification
│  ├─ Right to restrict processing
│  └─ Right to data portability
├─ Privacy impact assessment required
├─ Data breach notification (72 hours)
└─ Data Protection Officer may be required

CCPA (California):
├─ Right to know about collected data
├─ Right to delete personal information
├─ Right to opt-out of sale
├─ Right to non-discrimination
└─ Opt-in for minors under 16

Other Laws:
├─ Brazil LGPD: Similar to GDPR
├─ India DPDP: Emerging framework
└─ Singapore PDPA: Consent-based
```

---

## Ethical Guidelines

### Core Ethical Principles

```
The Five Pillars of Ethical OSINT:

1. LEGALITY
   ├─ Always comply with applicable laws
   ├─ Understand jurisdictional requirements
   ├─ Get written authorization when required
   └─ Document compliance

2. TRANSPARENCY
   ├─ Disclose who you are and your purpose
   ├─ Explain data usage to subjects
   ├─ Be honest about collection methods
   └─ Avoid deception

3. PROPORTIONALITY
   ├─ Data collection matches stated purpose
   ├─ Use least invasive methods
   ├─ Minimize data retention
   └─ Avoid excessive collection

4. RESPECT FOR PRIVACY
   ├─ Protect personal information
   ├─ Minimize PII collection
   ├─ Secure all collected data
   └─ Honor privacy rights

5. ACCOUNTABILITY
   ├─ Document all activities
   ├─ Maintain audit trails
   ├─ Be prepared to justify decisions
   └─ Report violations
```

### Ethical Decision Framework

```
Before Using DorkEye, Ask:

┌─────────────────────────────────────────┐
│ 1. Do I have authorization?             │
│    □ Yes - Proceed                      │
│    □ No - Stop                          │
│    □ Uncertain - Seek clarification     │
└─────────────────────────────────────────┘
            ↓
┌─────────────────────────────────────────┐
│ 2. Is my purpose legitimate?            │
│    □ Authorized security testing       │
│    □ Bug bounty program                 │
│    □ Academic research                  │
│    □ Public security analysis           │
│    □ Other - Document rationale         │
└─────────────────────────────────────────┘
            ↓
┌─────────────────────────────────────────┐
│ 3. Is the data collection justified?    │
│    □ Minimum necessary data             │
│    □ Legitimate security purpose        │
│    □ No excessive collection            │
│    □ Compliant with regulations         │
└─────────────────────────────────────────┘
            ↓
┌─────────────────────────────────────────┐
│ 4. Will I protect collected data?       │
│    □ Encrypt sensitive data             │
│    □ Limit access                       │
│    □ Secure storage/transmission        │
│    □ Delete when no longer needed       │
└─────────────────────────────────────────┘
            ↓
┌─────────────────────────────────────────┐
│ 5. Will I disclose findings responsibly?│
│    □ Contact affected party first       │
│    □ Allow time for patching            │
│    □ Follow responsible disclosure      │
│    □ Protect researcher anonymity       │
└─────────────────────────────────────────┘
            ↓
┌─────────────────────────────────────────┐
│ If ALL answered ✓ - Proceed             │
│ If ANY answered ✗ - Reconsider          │
└─────────────────────────────────────────┘
```

### Ethical Use Cases vs Misuse

#### ✅ ETHICAL USAGE SCENARIOS

```
Scenario 1: Authorized Security Assessment
──────────────────────────────────────────
Situation:
  - Organization: TechCorp Inc.
  - Engagement: Penetration testing contract
  - Scope: example.com only
  - Duration: March 1-15, 2026
  - Authorization: Written SOW signed by CTO

OSINT Activities:
  ✓ Search for public information about example.com
  ✓ Review DNS records and WHOIS data
  ✓ Analyze search engine results
  ✓ Check public repositories for exposed code
  ✓ Query Shodan for exposed services
  ✗ Do NOT access systems in unauthorized ways
  ✗ Do NOT attack employees
  ✗ Do NOT access subsidiary domains
  ✗ Do NOT retain data after engagement ends

Ethical Considerations:
  → Only use data for agreed purpose
  → Secure all findings during engagement
  → Destroy data per contract terms
  → Report findings confidentially
  → Respect timeline and scope

Scenario 2: Bug Bounty Program
──────────────────────────────
Situation:
  - Program: HackerOne program for Example Corp
  - Scope: example.com and api.example.com
  - In Scope: Web application vulnerabilities
  - Out of Scope: Social engineering, network infrastructure

OSINT Activities:
  ✓ Enumerate subdomains within scope
  ✓ Identify technologies used
  ✓ Research known vulnerabilities
  ✓ Search for public information
  ✗ Do NOT target out-of-scope systems
  ✗ Do NOT perform social engineering
  ✗ Do NOT access systems beyond testing
  ✗ Do NOT share findings before disclosure

Ethical Considerations:
  → Follow program rules explicitly
  → Report findings through proper channel
  → Don't republish without permission
  → Be respectful and professional
  → Allow reasonable time for remediation

Scenario 3: Academic Research
────────────────────────────────
Situation:
  - Institution: University Research Lab
  - Topic: "Security Configuration Analysis"
  - Approval: IRB approval (reference #123456)
  - Publication: Peer-reviewed journal

OSINT Activities:
  ✓ Collect and analyze public data
  ✓ Anonymize findings in publication
  ✓ Aggregate results without identifiers
  ✓ Present findings to advance knowledge
  ✗ Do NOT identify specific organizations
  ✗ Do NOT enable attacks
  ✗ Do NOT violate privacy regulations
  ✗ Do NOT access private systems

Ethical Considerations:
  → Obtain IRB/ethics approval
  → Anonymize all data
  → Focus on knowledge advancement
  → Consider dual-use implications
  → Responsible disclosure of findings
```

#### ❌ UNETHICAL/ILLEGAL USAGE SCENARIOS

```
Scenario 1: Unauthorized Reconnaissance
─────────────────────────────────────────
❌ ILLEGAL ACTIVITY:
  - Scanning competitor's network
  - No authorization obtained
  - Intent: Corporate espionage
  - Data: Sensitive infrastructure details

VIOLATIONS:
  ├─ Computer Fraud and Abuse Act (CFAA)
  ├─ Unauthorized network access
  ├─ Economic espionage
  └─ Potential wire fraud

CONSEQUENCES:
  ├─ Federal criminal prosecution
  ├─ Up to 10 years imprisonment
  ├─ Fines up to $300,000
  ├─ Civil damages
  └─ Permanent criminal record

Scenario 2: Personal Stalking/Harassment
──────────────────────────────────────────
❌ ILLEGAL ACTIVITY:
  - Using OSINT to track ex-partner
  - Gathering location information
  - Monitoring social media activity
  - Intent: Harassment/control

VIOLATIONS:
  ├─ Stalking statutes
  ├─ Cyberstalking laws
  ├─ Privacy violations
  └─ Harassment ordinances

CONSEQUENCES:
  ├─ Criminal charges
  ├─ Restraining orders
  ├─ Prison time (typically 1-5 years)
  ├─ Permanent criminal record
  ├─ Civil lawsuits
  └─ Victim safety at risk

Scenario 3: Data Extortion/Ransomware
──────────────────────────────────────
❌ ILLEGAL ACTIVITY:
  - OSINT to identify valuable targets
  - Reconnaissance for ransomware attacks
  - Intent: Financial extortion
  - Outcome: Data theft and encryption

VIOLATIONS:
  ├─ Computer fraud
  ├─ Wire fraud
  ├─ Extortion
  ├─ Ransomware statutes (PREVENT Act)
  └─ Money laundering

CONSEQUENCES:
  ├─ Federal prosecution
  ├─ 10-20+ years imprisonment
  ├─ Millions in restitution
  ├─ Criminal asset forfeiture
  └─ International law enforcement pursuit
```

---

## Compliance Requirements

### Legal Compliance Checklist

```
BEFORE USING DORKEYE:

Authorization:
  ☐ Written permission from system owner
  ☐ Defined scope documented
  ☐ Authorized timeline specified
  ☐ Authorized user identified
  ☐ Purpose clearly stated

Data Protection:
  ☐ Privacy policy reviewed
  ☐ Applicable laws understood (GDPR, CCPA, etc.)
  ☐ Data handling procedures in place
  ☐ Encryption for storage/transmission
  ☐ Access controls implemented

Documentation:
  ☐ Authorization letter saved
  ☐ Activity log maintained
  ☐ Data inventory created
  ☐ Incident reporting procedure defined
  ☐ Legal review completed

Risk Management:
  ☐ Insurance/liability coverage verified
  ☐ Incident response plan prepared
  ☐ Data breach notification process ready
  ☐ Legal counsel identified
  ☐ Chain of custody procedures

Post-Engagement:
  ☐ Data securely destroyed
  ☐ Client report delivered
  ☐ Findings disclosed responsibly
  ☐ Contract closure documented
  ☐ Disputes resolved professionally
```

### Industry Standards

#### **SANS Ethics Code**
```
1. Act with integrity
2. Respect the privacy of others
3. Protect the confidentiality of information
4. Act lawfully
5. Improve and maintain professional competence
```

#### **NIST Cybersecurity Framework**
```
Governance:
├─ Policies and procedures
├─ Risk management
├─ Legal compliance
└─ Ethical standards

Management:
├─ Asset inventory
├─ Access controls
├─ Monitoring and logging
└─ Incident response

Technical:
├─ Security controls
├─ Vulnerability management
├─ Encryption
└─ Network security
```

---

## Responsible Disclosure

### Vulnerability Disclosure Process

```
Stage 1: DISCOVERY
┌─────────────────────────────────────┐
│ Found Security Vulnerability        │
│ ✓ Document thoroughly               │
│ ✓ Note exact timing/version         │
│ ✓ Verify reproduction steps         │
│ ✓ Assess impact/severity            │
└────────────┬────────────────────────┘
             │
Stage 2: IDENTIFICATION
┌─────────────────────────────────────┐
│ Identify Responsible Party          │
│ ✓ Find correct contact              │
│ ✓ Locate security coordinator       │
│ ✓ Review responsible disclosure     │
│   policy                            │
│ ✓ Verify contact is legitimate      │
└────────────┬────────────────────────┘
             │
Stage 3: NOTIFICATION
┌─────────────────────────────────────┐
│ Contact Organization First          │
│ ✓ Send to security contact          │
│ ✓ Do NOT publish publicly           │
│ ✓ Be professional & clear           │
│ ✓ Include severity assessment       │
│ ✓ Offer proof of concept (optional) │
│ ✓ Suggest remediation if possible   │
└────────────┬────────────────────────┘
             │
Stage 4: WAITING PERIOD
┌─────────────────────────────────────┐
│ Standard Timeline:                  │
│ • 90 days: Default waiting period   │
│ • 45 days: For critical issues      │
│ • Extension: If patching in progress│
│ • Escalation: If no response        │
│                                     │
│ Do NOT disclose during this period  │
└────────────┬────────────────────────┘
             │
Stage 5: REMEDIATION VERIFICATION
┌─────────────────────────────────────┐
│ Confirm Fix Status                  │
│ ✓ Verify patch applied              │
│ ✓ Test remediation                  │
│ ✓ Confirm issue resolved            │
│ ✓ Get approval to disclose          │
└────────────┬────────────────────────┘
             │
Stage 6: PUBLIC DISCLOSURE
┌─────────────────────────────────────┐
│ After Fix & Approval:               │
│ ✓ Coordinate timing with vendor     │
│ ✓ Provide fair warning (1-2 weeks)  │
│ ✓ Publish detailed disclosure       │
│ ✓ Credit researchers/discoverers    │
│ ✓ Include remediation guidance      │
│ ✓ Share lessons learned             │
└─────────────────────────────────────┘
```

### Disclosure Best Practices

```
GOOD DISCLOSURE:
✓ Professional tone and language
✓ Technical accuracy in description
✓ Clear reproduction steps
✓ Demonstrated impact/severity
✓ Suggested remediations
✓ Reasonable timeline
✓ Good faith intent
✓ Respect for vendor's process

POOR DISCLOSURE:
✗ Angry or accusatory tone
✗ Public disclosure without notice
✗ Incomplete information
✗ Exaggerated claims
✗ Threatening language
✗ Unrealistic timelines
✗ Assumed bad faith
✗ Disregard for processes

EXAMPLE GOOD DISCLOSURE EMAIL:
─────────────────────────────────
Subject: [SECURITY] Vulnerability Report - Example Corp

Dear Security Team,

I've discovered a potential security vulnerability in 
your authentication system and am reporting this responsibly
per your disclosure policy.

VULNERABILITY DETAILS:
Type: SQL Injection
Severity: High
Location: /login.php, 'username' parameter
CVE: (pending)

TECHNICAL DETAILS:
The login form fails to properly sanitize user input in
the username field. This allows SQL injection attacks.

Reproduction Steps:
1. Navigate to https://example.com/login
2. Enter: ' OR '1'='1' --
3. Observe authentication bypass

IMPACT:
An attacker could bypass authentication and access user
accounts without valid credentials.

TIMELINE:
- 2026-06-17: Initial report
- 2026-06-24: Expected acknowledgment
- 2026-09-24: 90-day deadline for patch
- 2026-10-01: Public disclosure (if patched)

SUGGESTED FIX:
Use parameterized queries and input validation.

Please confirm receipt and let me know your remediation
timeline. I'm happy to discuss further.

Best regards,
[Your Name]
[Contact Information]
```

---

## Acceptable Use Policy

### What You CAN Use DorkEye For

```
✓ AUTHORIZED ACTIVITIES:

Security Testing:
├─ Authorized penetration testing
├─ Vulnerability assessments
├─ Security audits (with permission)
└─ Red team exercises (with authorization)

Bug Bounties:
├─ Authorized bug bounty programs
├─ Within defined scope only
└─ Following program rules

Academic Research:
├─ Published security research
├─ Peer-reviewed studies
├─ Educational purposes
└─ With proper IRB approval

Threat Intelligence:
├─ Monitoring known threats
├─ Analyzing security trends
├─ Industry threat research
└─ Non-identifying analysis

Public Information Analysis:
├─ News and media analysis
├─ Public record review
├─ Open source intelligence
└─ Legal public data sources

Own Asset Testing:
├─ Testing systems you own
├─ Testing contracted systems
├─ Internal security testing
└─ Development environment testing
```

### What You CANNOT Use DorkEye For

```
✗ PROHIBITED ACTIVITIES:

Unauthorized Access:
├─ Systems without permission
├─ Exceeding authorized scope
├─ Other people's computers
└─ Government systems (without authorization)

Harassment/Stalking:
├─ Tracking individuals
├─ Monitoring without consent
├─ Gathering data for harassment
└─ Violating privacy/restraining orders

Criminal Activity:
├─ Data theft
├─ Extortion
├─ Fraud
├─ Ransomware preparation
└─ Identity theft

Intellectual Property Theft:
├─ Trade secret theft
├─ Patent infringement discovery for misuse
├─ Copyright circumvention
└─ Reverse engineering without authorization

Privacy Violations:
├─ Violating GDPR, CCPA, or similar laws
├─ Gathering PII without legal basis
├─ Selling personal data
└─ Publishing PII without consent

Terrorism/Illegal Activity:
├─ Supporting illegal organizations
├─ Preparing for violent acts
├─ Facilitating terrorism
└─ Assisting with illegal activities
```

---

## Risk Management

### Legal Risk Assessment

```
Risk Level Analysis:

LOW RISK (Green Zone):
✓ Clear written authorization
✓ Well-defined scope
✓ Legitimate security purpose
✓ Professional engagement
✓ Good documentation
→ Proceed with confidence

MEDIUM RISK (Yellow Zone):
⚠ Ambiguous scope
⚠ Verbal authorization only
⚠ Research gray area
⚠ Limited documentation
→ Seek legal counsel before proceeding

HIGH RISK (Red Zone):
✗ No authorization
✗ Unclear scope
✗ Questionable purpose
✗ Poor documentation
✗ Privacy concerns
→ DO NOT PROCEED without legal review

LEGAL VIOLATIONS (Black Zone):
✗✗ Clearly prohibited
✗✗ Unauthorized access likely
✗✗ Criminal intent apparent
✗✗ Violation of laws virtually certain
→ DO NOT USE
```

### Liability Management

```
Insurance Needs:
├─ E&O (Errors & Omissions) Insurance
│  └─ Coverage: $1M-$3M typical
│
├─ Cyber Liability Insurance
│  └─ Coverage: Data breach, breach notification costs
│
├─ Professional Liability
│  └─ Coverage: Negligence, contract disputes
│
└─ Legal Expense Insurance
   └─ Coverage: Legal defense costs

Contractual Protections:
├─ Liability limitations
├─ Indemnification clauses
├─ Non-disclosure agreements
├─ Scope of work definition
├─ Timeline and deliverables
└─ Dispute resolution clauses
```

---

## License & Terms

### DorkEye License

```
DorkEye is released under the MIT License.

IMPORTANT DISCLAIMER:
────────────────────

This tool is provided for educational and authorized 
security testing purposes only.

Users are SOLELY RESPONSIBLE for:
├─ Obtaining proper authorization
├─ Complying with all applicable laws
├─ Understanding ethical implications
├─ Protecting privacy of others
├─ Using the tool responsibly
└─ Any damages from misuse

The authors assume NO LIABILITY for:
├─ Unauthorized access
├─ Data theft or loss
├─ Harassment or harm
├─ Violation of laws
├─ Negligent use
└─ Misuse by third parties

By using DorkEye, you agree to:
✓ Use only for authorized purposes
✓ Comply with all laws
✓ Not cause harm
✓ Accept full responsibility
✓ Indemnify authors/contributors
└─ Hold DorkEye maintainers harmless
```

### Jurisdiction

```
This tool and its use are governed by:

Primary Jurisdiction: United States
├─ Federal laws (CFAA, DMCA, etc.)
├─ State laws (varies by state)
└─ Common law principles

International Users:
├─ Your local laws still apply
├─ Must comply with local regulations
├─ GDPR/CCPA if applicable
└─ Additional national laws as needed

Dispute Resolution:
├─ Governed by MIT License
├─ Binding arbitration (if applicable)
└─ Venue: State of maintainer
```

---

## Resources

### Legal Resources

- **Computer Fraud and Abuse Act**: [18 U.S.C. § 1030](https://www.law.cornell.edu/uscode/text/18/1030)
- **GDPR Full Text**: [GDPR Portal](https://gdpr-info.eu/)
- **CCPA Text**: [California Consumer Privacy Act](https://cppa.ca.gov/)
- **NIST Framework**: [Cybersecurity Framework](https://www.nist.gov/cyberframework)

### Ethical Guidelines

- **SANS Code of Ethics**: [SANS Security Essentials](https://www.sans.org/)
- **EC-Council Code**: [Certified Ethical Hacker](https://www.eccouncil.org/)
- **ISC2 Code**: [Certified Information Systems Security Professional](https://www.isc2.org/)

### Responsible Disclosure

- **HackerOne Disclosure Guidelines**: [H1 Best Practices](https://www.hackerone.com/)
- **Bugcrowd Disclosure**: [Responsible Disclosure](https://www.bugcrowd.com/)
- **CERT/CC**: [Vulnerability Disclosure](https://www.cert.org/)

---

## Acknowledgments

This legal and ethical framework was developed with input from:
- Legal professionals specializing in cybersecurity
- Ethical hackers and security researchers
- Privacy advocates
- Compliance professionals
- Academic institutions

**Last Updated**: 2026-06-17

---

## Contact

For legal questions or concerns:
- Email: legal@dorkeye.com
- Responsible Disclosure: security@dorkeye.com
- General Questions: info@dorkeye.com

**IMPORTANT**: This document is for informational purposes only and does not constitute legal advice. Consult with a qualified attorney in your jurisdiction for legal guidance specific to your situation.
