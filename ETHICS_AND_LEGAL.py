#!/usr/bin/env python3
"""
Legal & Ethical Guidelines - DorkEye OSINT Tool

Document Type: Legal & Ethical Framework
Version: 1.0
Last Updated: 2026-06-17
"""

def display_legal_guidelines():
    """Display legal and ethical guidelines"""
    
    guidelines_content = """
# Legal & Ethical Guidelines - DorkEye OSINT Tool

**Document Type**: Legal & Ethical Framework  
**Version**: 1.0  
**Last Updated**: 2026-06-17  

---

## Legal Framework

### Applicable Laws

DorkEye users must comply with all applicable laws in their jurisdiction:

#### **United States**

Key Statutes:
- Computer Fraud and Abuse Act (CFAA)
  - Prohibits unauthorized access to computer systems
  - Penalties: Up to 10 years imprisonment
  - Civil penalties: Up to $300,000

- Digital Millennium Copyright Act (DMCA)
  - Prohibits circumventing security measures
  - Penalties: Up to 5 years imprisonment

- Electronic Communications Privacy Act (ECPA)
  - Protects electronic communications privacy
  - Penalties: Up to 5 years imprisonment + fines

#### **European Union**

Key Regulations:
- General Data Protection Regulation (GDPR)
  - Applies to all EU residents' data
  - Fines: Up to EUR20M or 4% of revenue
  - Requirements: Lawful basis, data subject rights, privacy by design

- ePrivacy Directive
  - Protects electronic communications
  - Requires consent for monitoring

- Computer Misuse Directive
  - Illegal system access
  - Interference with data
  - Penalties: Up to 2 years imprisonment

#### **Canada**

Key Statutes:
- Criminal Code § 342, 361, 430
  - Computer fraud and abuse provisions
  - Penalties: Up to 10 years imprisonment

- PIPEDA (Personal Information Protection and Electronic Documents Act)
  - Privacy and data protection law
  - Fines: Up to CAD $10,000

---

## Ethical Guidelines

### Core Ethical Principles

The Five Pillars of Ethical OSINT:

1. **LEGALITY**
   - Always comply with applicable laws
   - Understand jurisdictional requirements
   - Get written authorization when required
   - Document compliance

2. **TRANSPARENCY**
   - Disclose who you are and your purpose
   - Explain data usage to subjects
   - Be honest about collection methods
   - Avoid deception

3. **PROPORTIONALITY**
   - Data collection matches stated purpose
   - Use least invasive methods
   - Minimize data retention
   - Avoid excessive collection

4. **RESPECT FOR PRIVACY**
   - Protect personal information
   - Minimize PII collection
   - Secure all collected data
   - Honor privacy rights

5. **ACCOUNTABILITY**
   - Document all activities
   - Maintain audit trails
   - Be prepared to justify decisions
   - Report violations

---

## Acceptable Use

### What You CAN Use DorkEye For

AUTHORIZED ACTIVITIES:

Security Testing:
- Authorized penetration testing
- Vulnerability assessments
- Security audits (with permission)
- Red team exercises (with authorization)

Bug Bounties:
- Authorized bug bounty programs
- Within defined scope only
- Following program rules

Academic Research:
- Published security research
- Peer-reviewed studies
- Educational purposes
- With proper IRB approval

Own Asset Testing:
- Testing systems you own
- Testing contracted systems
- Internal security testing
- Development environment testing

### What You CANNOT Use DorkEye For

PROHIBITED ACTIVITIES:

Unauthorized Access:
- Systems without permission
- Exceeding authorized scope
- Other people's computers
- Government systems (without authorization)

Harassment/Stalking:
- Tracking individuals
- Monitoring without consent
- Gathering data for harassment
- Violating privacy/restraining orders

Criminal Activity:
- Data theft
- Extortion
- Fraud
- Ransomware preparation
- Identity theft

Privacy Violations:
- Violating GDPR, CCPA, or similar laws
- Gathering PII without legal basis
- Selling personal data
- Publishing PII without consent

---

## Responsible Disclosure

### Vulnerability Disclosure Process

When you find a security vulnerability:

1. **DISCOVERY**
   - Document thoroughly
   - Note exact timing/version
   - Verify reproduction steps
   - Assess impact/severity

2. **IDENTIFICATION**
   - Find correct contact
   - Locate security coordinator
   - Review responsible disclosure policy
   - Verify contact is legitimate

3. **NOTIFICATION**
   - Contact organization first
   - Do NOT publish publicly
   - Be professional & clear
   - Include severity assessment

4. **WAITING PERIOD**
   - Standard: 90 days for fixes
   - 45 days: For critical issues
   - Extension: If patching in progress
   - Do NOT disclose during this period

5. **REMEDIATION VERIFICATION**
   - Verify patch applied
   - Test remediation
   - Confirm issue resolved
   - Get approval to disclose

6. **PUBLIC DISCLOSURE**
   - After fix & approval
   - Coordinate timing with vendor
   - Provide fair warning (1-2 weeks)
   - Credit researchers/discoverers
   - Include remediation guidance

### Best Practices

GOOD DISCLOSURE:
- Professional tone and language
- Technical accuracy in description
- Clear reproduction steps
- Demonstrated impact/severity
- Suggested remediations
- Reasonable timeline
- Good faith intent

POOR DISCLOSURE:
- Angry or accusatory tone
- Public disclosure without notice
- Incomplete information
- Exaggerated claims
- Threatening language
- Unrealistic timelines
- Disregard for processes

---

## Compliance Requirements

### Legal Compliance Checklist

BEFORE USING DORKEYE:

Authorization:
- Written permission from system owner
- Defined scope documented
- Authorized timeline specified
- Authorized user identified
- Purpose clearly stated

Data Protection:
- Privacy policy reviewed
- Applicable laws understood
- Data handling procedures in place
- Encryption for storage/transmission
- Access controls implemented

Documentation:
- Authorization letter saved
- Activity log maintained
- Data inventory created
- Incident reporting procedure defined
- Legal review completed

---

## Risk Management

### Legal Risk Assessment

Risk Level Analysis:

LOW RISK (Green Zone):
- Clear written authorization
- Well-defined scope
- Legitimate security purpose
- Professional engagement
- Good documentation
→ Proceed with confidence

MEDIUM RISK (Yellow Zone):
- Ambiguous scope
- Verbal authorization only
- Research gray area
- Limited documentation
→ Seek legal counsel before proceeding

HIGH RISK (Red Zone):
- No authorization
- Unclear scope
- Questionable purpose
- Poor documentation
- Privacy concerns
→ DO NOT PROCEED without legal review

LEGAL VIOLATIONS (Black Zone):
- Clearly prohibited
- Unauthorized access likely
- Criminal intent apparent
- Violation of laws virtually certain
→ DO NOT USE

---

## License & Terms

### DorkEye License

DorkEye is released under the MIT License.

IMPORTANT DISCLAIMER:
────────────────────

This tool is provided for educational and authorized security testing 
purposes only.

Users are SOLELY RESPONSIBLE for:
- Obtaining proper authorization
- Complying with all applicable laws
- Understanding ethical implications
- Protecting privacy of others
- Using the tool responsibly

By using DorkEye, you agree to:
- Use only for authorized purposes
- Comply with all laws
- Not cause harm
- Accept full responsibility
- Indemnify authors/contributors

---

**Last Updated**: 2026-06-17

For legal questions: legal@dorkeye.com
For responsible disclosure: security@dorkeye.com
General questions: info@dorkeye.com

IMPORTANT: This document is for informational purposes only and does not 
constitute legal advice. Consult with a qualified attorney in your jurisdiction 
for legal guidance specific to your situation.
"""
    
    print(guidelines_content)


if __name__ == "__main__":
    display_legal_guidelines()
    input("\nPress Enter to exit...")
