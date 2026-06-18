"""
Multi-agent analysis pipeline
"""

from typing import List, Dict, Optional
from .scanner import SecurityScanner
import requests
from abc import ABC, abstractmethod


class Agent(ABC):
    """Base agent class"""
    
    @abstractmethod
    def analyze(self, data: Dict) -> Dict:
        """Analyze data"""
        pass


class SQLiDetectionAgent(Agent):
    """Agent for SQL injection detection"""
    
    def __init__(self):
        self.scanner = SecurityScanner()
    
    def analyze(self, data: Dict) -> Dict:
        """Analyze for SQL injections"""
        content = data.get("content", "")
        url = data.get("url", "")
        
        findings = self.scanner.scan_sqli(content, url)
        
        return {
            "agent": "SQLi Detection",
            "findings": [
                {
                    "type": f.type,
                    "severity": f.severity,
                    "location": f.location,
                    "pattern": f.pattern,
                    "description": f.description
                }
                for f in findings
            ],
            "count": len(findings)
        }


class SecretsDetectionAgent(Agent):
    """Agent for secrets/credentials detection"""
    
    def __init__(self):
        self.scanner = SecurityScanner()
    
    def analyze(self, data: Dict) -> Dict:
        """Analyze for exposed secrets"""
        content = data.get("content", "")
        url = data.get("url", "")
        
        findings = self.scanner.scan_credentials(content, url)
        
        return {
            "agent": "Secrets Detection",
            "findings": [
                {
                    "type": f.type,
                    "severity": f.severity,
                    "location": f.location,
                    "pattern": f.pattern,
                    "description": f.description
                }
                for f in findings
            ],
            "count": len(findings)
        }


class SecurityAnalysisAgent(Agent):
    """Agent for general security analysis"""
    
    def __init__(self):
        self.scanner = SecurityScanner()
    
    def analyze(self, data: Dict) -> Dict:
        """Perform security analysis"""
        content = data.get("content", "")
        url = data.get("url", "")
        
        findings = self.scanner.scan_all(content, url)
        
        # Group by severity
        by_severity = {}
        for finding in findings:
            severity = finding.severity
            if severity not in by_severity:
                by_severity[severity] = []
            by_severity[severity].append({
                "type": finding.type,
                "location": finding.location,
                "pattern": finding.pattern,
                "description": finding.description
            })
        
        return {
            "agent": "Security Analysis",
            "findings_by_severity": by_severity,
            "total_findings": len(findings),
            "critical": len(by_severity.get("CRITICAL", [])),
            "high": len(by_severity.get("HIGH", [])),
            "medium": len(by_severity.get("MEDIUM", []))
        }


class MultiAgentAnalyzer:
    """Orchestrate multiple agents for comprehensive analysis"""
    
    def __init__(self):
        self.agents: List[Agent] = [
            SQLiDetectionAgent(),
            SecretsDetectionAgent(),
            SecurityAnalysisAgent()
        ]
    
    def analyze(self, data: Dict) -> Dict:
        """Run all agents and aggregate results"""
        results = {
            "timestamp": None,
            "url": data.get("url", ""),
            "agents": []
        }
        
        for agent in self.agents:
            agent_result = agent.analyze(data)
            results["agents"].append(agent_result)
        
        # Calculate summary
        total_critical = sum(
            agent.get("findings", []) for agent in results["agents"]
            if any(f.get("severity") == "CRITICAL" for f in agent.get("findings", []))
        )
        
        results["summary"] = {
            "total_agents": len(self.agents),
            "total_findings": sum(
                agent.get("count", 0) for agent in results["agents"]
            )
        }
        
        return results
    
    def add_agent(self, agent: Agent) -> None:
        """Add custom agent"""
        self.agents.append(agent)
    
    def get_agents(self) -> List[Agent]:
        """Get list of agents"""
        return self.agents.copy()
