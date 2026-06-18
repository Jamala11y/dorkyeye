"""
Advanced HTML report generator with selective result saving
"""

import json
from datetime import datetime
from typing import Dict, List, Optional
from pathlib import Path


class ReportGenerator:
    """Generate comprehensive HTML reports"""
    
    def __init__(self, output_dir: str = "reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_html_report(
        self,
        title: str,
        data: Dict,
        filters: Optional[Dict] = None
    ) -> str:
        """Generate HTML report with optional filtering"""
        filtered_data = self._apply_filters(data, filters) if filters else data
        
        html_content = self._build_html_template(title, filtered_data)
        
        # Save report
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = self.output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return str(filepath)
    
    def _apply_filters(self, data: Dict, filters: Dict) -> Dict:
        """Apply filters to results"""
        filtered = data.copy()
        
        # Filter by severity
        if "severity" in filters:
            severity_level = filters["severity"]
            if "findings" in filtered:
                filtered["findings"] = [
                    f for f in filtered["findings"]
                    if f.get("severity", "").upper() == severity_level.upper()
                ]
        
        # Filter by type
        if "type" in filters:
            finding_type = filters["type"]
            if "findings" in filtered:
                filtered["findings"] = [
                    f for f in filtered["findings"]
                    if finding_type.lower() in f.get("type", "").lower()
                ]
        
        # Filter by date range
        if "date_from" in filters and "date_to" in filters:
            # Implement date filtering if needed
            pass
        
        return filtered
    
    def _build_html_template(self, title: str, data: Dict) -> str:
        """Build HTML report template"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - DorkEye Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .metadata {{
            background: #f8f9fa;
            padding: 20px 40px;
            border-bottom: 1px solid #dee2e6;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }}
        
        .meta-item {{
            border-left: 4px solid #667eea;
            padding-left: 15px;
        }}
        
        .meta-label {{
            font-size: 0.9em;
            color: #6c757d;
            text-transform: uppercase;
            font-weight: 600;
        }}
        
        .meta-value {{
            font-size: 1.2em;
            color: #333;
            margin-top: 5px;
            font-weight: 500;
        }}
        
        .content {{
            padding: 40px;
        }}
        
        .section {{
            margin-bottom: 40px;
        }}
        
        .section h2 {{
            color: #667eea;
            font-size: 1.8em;
            margin-bottom: 20px;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }}
        
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .summary-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        
        .summary-card .number {{
            font-size: 2.5em;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        
        .summary-card .label {{
            font-size: 0.95em;
            opacity: 0.9;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        th {{
            background: #667eea;
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #dee2e6;
        }}
        
        tr:hover {{
            background: #f8f9fa;
        }}
        
        .severity-critical {{
            background: #fff3cd;
            color: #856404;
            padding: 4px 8px;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }}
        
        .severity-high {{
            background: #f8d7da;
            color: #721c24;
            padding: 4px 8px;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }}
        
        .severity-medium {{
            background: #d1ecf1;
            color: #0c5460;
            padding: 4px 8px;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }}
        
        .footer {{
            background: #f8f9fa;
            padding: 20px 40px;
            text-align: center;
            color: #6c757d;
            border-top: 1px solid #dee2e6;
            font-size: 0.9em;
        }}
        
        .code {{
            background: #f5f5f5;
            border-left: 3px solid #667eea;
            padding: 10px 15px;
            margin: 10px 0;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            overflow-x: auto;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 DorkEye Report</h1>
            <p>{title}</p>
        </div>
        
        <div class="metadata">
            <div class="meta-item">
                <div class="meta-label">Generated</div>
                <div class="meta-value">{timestamp}</div>
            </div>
            <div class="meta-item">
                <div class="meta-label">Framework</div>
                <div class="meta-value">DorkEye v1.0</div>
            </div>
            <div class="meta-item">
                <div class="meta-label">Status</div>
                <div class="meta-value">✓ Complete</div>
            </div>
        </div>
        
        <div class="content">
            {self._generate_summary_section(data)}
            {self._generate_findings_section(data)}
            {self._generate_agents_section(data)}
        </div>
        
        <div class="footer">
            <p>DorkEye OSINT Framework | Automated Google Dorking & Security Analysis</p>
            <p>Report generated on {timestamp}</p>
        </div>
    </div>
</body>
</html>
"""
        return html
    
    def _generate_summary_section(self, data: Dict) -> str:
        """Generate summary section"""
        summary = data.get("summary", {})
        
        return f"""
<div class="section">
    <h2>Summary</h2>
    <div class="summary">
        <div class="summary-card">
            <div class="number">{summary.get('total_findings', 0)}</div>
            <div class="label">Total Findings</div>
        </div>
        <div class="summary-card">
            <div class="number">{summary.get('total_agents', 0)}</div>
            <div class="label">Agents</div>
        </div>
    </div>
</div>
"""
    
    def _generate_findings_section(self, data: Dict) -> str:
        """Generate findings section"""
        findings = data.get("findings", [])
        
        if not findings:
            return "<div class='section'><h2>Findings</h2><p>No findings detected.</p></div>"
        
        table_rows = ""
        for finding in findings:
            severity_class = f"severity-{finding.get('severity', 'medium').lower()}"
            table_rows += f"""
            <tr>
                <td>{finding.get('type', 'Unknown')}</td>
                <td><span class="{severity_class}">{finding.get('severity', 'N/A')}</span></td>
                <td>{finding.get('location', 'N/A')}</td>
                <td><div class="code">{finding.get('pattern', 'N/A')[:100]}</div></td>
            </tr>
            """
        
        return f"""
<div class="section">
    <h2>Findings</h2>
    <table>
        <thead>
            <tr>
                <th>Type</th>
                <th>Severity</th>
                <th>Location</th>
                <th>Pattern</th>
            </tr>
        </thead>
        <tbody>
            {table_rows}
        </tbody>
    </table>
</div>
"""
    
    def _generate_agents_section(self, data: Dict) -> str:
        """Generate agents analysis section"""
        agents = data.get("agents", [])
        
        if not agents:
            return ""
        
        agents_html = ""
        for agent in agents:
            findings_count = agent.get("count", 0)
            agents_html += f"""
            <div style="margin-bottom: 20px; padding: 15px; background: #f8f9fa; border-left: 4px solid #667eea; border-radius: 4px;">
                <h3 style="color: #667eea; margin-bottom: 10px;">{agent.get('agent', 'Unknown Agent')}</h3>
                <p>Findings: <strong>{findings_count}</strong></p>
            </div>
            """
        
        return f"""
<div class="section">
    <h2>Agent Analysis</h2>
    {agents_html}
</div>
"""
    
    def generate_json_report(
        self,
        title: str,
        data: Dict,
        filters: Optional[Dict] = None
    ) -> str:
        """Generate JSON report"""
        filtered_data = self._apply_filters(data, filters) if filters else data
        
        report = {
            "title": title,
            "timestamp": datetime.now().isoformat(),
            "framework": "DorkEye",
            "version": "1.0",
            "data": filtered_data
        }
        
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.output_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)
        
        return str(filepath)
