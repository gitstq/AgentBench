"""
Report generator - exports audit results in multiple formats.
"""

import json
import os
import time
from typing import List, Dict, Any, Optional
from datetime import datetime

from .models import Conversation
from .engine import AuditResult, BenchmarkResult


class ReportGenerator:
    """Generates audit reports in multiple formats."""

    def __init__(self, output_dir: str = "."):
        self.output_dir = output_dir

    def generate_json_report(
        self, result: AuditResult, filename: Optional[str] = None
    ) -> str:
        """Generate a JSON report.

        Args:
            result: The audit result to report.
            filename: Optional filename. If None, auto-generates.

        Returns:
            Path to the generated report file.
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audit_{result.conversation_id}_{timestamp}.json"

        filepath = os.path.join(self.output_dir, filename)
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)

        report_data = {
            "report_type": "audit",
            "generated_at": datetime.now().isoformat(),
            "agentbench_version": "1.0.0",
            "result": result.to_dict(),
        }

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)

        return filepath

    def generate_markdown_report(
        self, result: AuditResult, filename: Optional[str] = None
    ) -> str:
        """Generate a Markdown report.

        Args:
            result: The audit result to report.
            filename: Optional filename. If None, auto-generates.

        Returns:
            Path to the generated report file.
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audit_{result.conversation_id}_{timestamp}.md"

        filepath = os.path.join(self.output_dir, filename)
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)

        md = self._build_markdown(result)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(md)

        return filepath

    def generate_html_report(
        self, result: AuditResult, filename: Optional[str] = None
    ) -> str:
        """Generate an HTML report.

        Args:
            result: The audit result to report.
            filename: Optional filename. If None, auto-generates.

        Returns:
            Path to the generated report file.
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audit_{result.conversation_id}_{timestamp}.html"

        filepath = os.path.join(self.output_dir, filename)
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)

        html = self._build_html(result)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html)

        return filepath

    def generate_benchmark_report(
        self, benchmark: BenchmarkResult, filename: Optional[str] = None
    ) -> str:
        """Generate a benchmark comparison report in Markdown.

        Args:
            benchmark: The benchmark result to report.
            filename: Optional filename. If None, auto-generates.

        Returns:
            Path to the generated report file.
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"benchmark_{benchmark.benchmark_id}_{timestamp}.md"

        filepath = os.path.join(self.output_dir, filename)
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)

        md = self._build_benchmark_markdown(benchmark)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(md)

        return filepath

    def _get_score_color(self, score: float) -> str:
        """Get color indicator for a score."""
        if score >= 90:
            return "#28a745"  # green
        elif score >= 75:
            return "#ffc107"  # yellow
        elif score >= 60:
            return "#fd7e14"  # orange
        else:
            return "#dc3545"  # red

    def _get_score_emoji(self, score: float) -> str:
        """Get emoji indicator for a score."""
        if score >= 90:
            return "🟢"
        elif score >= 75:
            return "🟡"
        elif score >= 60:
            return "🟠"
        else:
            return "🔴"

    def _get_severity_emoji(self, severity: str) -> str:
        """Get emoji for severity level."""
        mapping = {
            "critical": "🔴",
            "high": "🟠",
            "medium": "🟡",
            "low": "🔵",
            "info": "⚪",
        }
        return mapping.get(severity, "⚪")

    def _build_markdown(self, result: AuditResult) -> str:
        """Build markdown content for an audit result."""
        lines = []
        lines.append("# 📊 AgentBench Audit Report")
        lines.append("")
        lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"**Agent:** {result.agent_name or 'N/A'}")
        lines.append(f"**LLM Backend:** {result.llm_backend or 'N/A'}")
        lines.append(f"**Conversation ID:** {result.conversation_id}")
        lines.append("")

        # Score overview
        score_emoji = self._get_score_emoji(result.overall_score)
        lines.append(f"## {score_emoji} Overall Score: {result.overall_score}/100")
        lines.append("")

        # Category scores
        lines.append("## 📈 Category Scores")
        lines.append("")
        lines.append("| Category | Score | Violations | Status |")
        lines.append("|----------|-------|------------|--------|")
        for cs in result.category_scores:
            emoji = self._get_score_emoji(cs.score)
            lines.append(
                f"| {cs.category.title()} | {cs.score}/100 | {cs.violations_count} | {emoji} |"
            )
        lines.append("")

        # Violations
        if result.violations:
            lines.append(f"## ⚠️ Violations ({len(result.violations)})")
            lines.append("")

            # Group by severity
            severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
            sorted_violations = sorted(
                result.violations,
                key=lambda v: severity_order.get(v.severity, 5),
            )

            for v in sorted_violations:
                sev_emoji = self._get_severity_emoji(v.severity)
                lines.append(f"### {sev_emoji} [{v.severity.upper()}] {v.rule_name}")
                lines.append(f"- **Rule ID:** `{v.rule_id}`")
                lines.append(f"- **Message:** {v.message}")
                if v.evidence:
                    lines.append(f"- **Evidence:** `{v.evidence[:200]}`")
                if v.suggestion:
                    lines.append(f"- **Suggestion:** {v.suggestion}")
                if v.location:
                    lines.append(f"- **Location:** {v.location}")
                lines.append("")

        # Summary
        if result.summary:
            lines.append("## 📋 Summary")
            lines.append("")
            lines.append("```")
            lines.append(result.summary)
            lines.append("```")
            lines.append("")

        # Meta info
        lines.append("---")
        lines.append(f"*Audit Duration: {result.audit_duration_ms:.2f}ms*")
        lines.append(f"*Rules Checked: {result.rules_checked}/{result.total_rules}*")
        lines.append("*Generated by [AgentBench](https://github.com/gitstq/AgentBench)*")

        return "\n".join(lines)

    def _build_html(self, result: AuditResult) -> str:
        """Build HTML content for an audit result."""
        score_color = self._get_score_color(result.overall_score)

        violations_html = ""
        if result.violations:
            severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
            sorted_violations = sorted(
                result.violations,
                key=lambda v: severity_order.get(v.severity, 5),
            )
            for v in sorted_violations:
                sev_color = self._get_score_color(
                    {"critical": 20, "high": 50, "medium": 70, "low": 90, "info": 100}.get(v.severity, 100)
                )
                violations_html += f"""
                <div class="violation" style="border-left: 4px solid {sev_color}; padding: 12px; margin: 8px 0; background: #f8f9fa; border-radius: 4px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <strong>{v.rule_name}</strong>
                        <span style="background: {sev_color}; color: white; padding: 2px 8px; border-radius: 12px; font-size: 12px;">{v.severity.upper()}</span>
                    </div>
                    <p style="margin: 8px 0 4px; color: #333;">{v.message}</p>
                    <p style="margin: 4px 0; color: #666; font-size: 14px;"><strong>Evidence:</strong> {v.evidence[:200]}</p>
                    <p style="margin: 4px 0; color: #28a745; font-size: 14px;"><strong>Suggestion:</strong> {v.suggestion}</p>
                </div>
                """

        categories_html = ""
        for cs in result.category_scores:
            cat_color = self._get_score_color(cs.score)
            bar_width = cs.score
            categories_html += f"""
            <div style="margin: 8px 0;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                    <span style="font-weight: 500;">{cs.category.title()}</span>
                    <span style="color: {cat_color}; font-weight: 600;">{cs.score}/100</span>
                </div>
                <div style="background: #e9ecef; border-radius: 4px; height: 8px;">
                    <div style="background: {cat_color}; height: 8px; border-radius: 4px; width: {bar_width}%;"></div>
                </div>
                <small style="color: #6c757d;">{cs.violations_count} issues found</small>
            </div>
            """

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AgentBench Audit Report - {result.agent_name or result.conversation_id}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f5f5f5; color: #333; }}
        .container {{ max-width: 900px; margin: 0 auto; padding: 20px; }}
        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 12px; margin-bottom: 20px; }}
        .header h1 {{ font-size: 24px; margin-bottom: 8px; }}
        .header .meta {{ opacity: 0.9; font-size: 14px; }}
        .score-card {{ background: white; padding: 30px; border-radius: 12px; text-align: center; margin-bottom: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
        .score-value {{ font-size: 64px; font-weight: 700; color: {score_color}; }}
        .score-label {{ font-size: 16px; color: #666; margin-top: 8px; }}
        .card {{ background: white; padding: 24px; border-radius: 12px; margin-bottom: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
        .card h2 {{ font-size: 18px; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid #f0f0f0; }}
        .footer {{ text-align: center; color: #999; font-size: 12px; margin-top: 20px; padding: 20px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 AgentBench Audit Report</h1>
            <div class="meta">
                Agent: {result.agent_name or 'N/A'} | LLM: {result.llm_backend or 'N/A'} | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>

        <div class="score-card">
            <div class="score-value">{result.overall_score}</div>
            <div class="score-label">Overall Compliance Score / 100</div>
        </div>

        <div class="card">
            <h2>📈 Category Scores</h2>
            {categories_html}
        </div>

        <div class="card">
            <h2>⚠️ Violations ({len(result.violations)})</h2>
            {violations_html if violations_html else '<p style="color: #28a745;">✅ No violations found!</p>'}
        </div>

        <div class="footer">
            <p>Generated by AgentBench v1.0.0 | Audit Duration: {result.audit_duration_ms:.2f}ms | Rules: {result.rules_checked}/{result.total_rules}</p>
        </div>
    </div>
</body>
</html>"""

    def _build_benchmark_markdown(self, benchmark: BenchmarkResult) -> str:
        """Build markdown content for a benchmark result."""
        lines = []
        lines.append("# 🏆 AgentBench Benchmark Report")
        lines.append("")
        lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"**Benchmark ID:** `{benchmark.benchmark_id}`")
        lines.append(f"**Participants:** {len(benchmark.results)}")
        lines.append("")

        # Rankings
        lines.append("## 🥇 Rankings")
        lines.append("")
        lines.append("| Rank | Agent | LLM Backend | Score | Violations |")
        lines.append("|------|-------|-------------|-------|------------|")
        for r in benchmark.rankings:
            medal = {1: "🥇", 2: "🥈", 3: "🥉"}.get(r["rank"], "  ")
            lines.append(
                f"| {medal} #{r['rank']} | {r['agent_name']} | {r['llm_backend']} | {r['overall_score']}/100 | {r['violations_count']} |"
            )
        lines.append("")

        # Detailed results
        lines.append("## 📊 Detailed Results")
        lines.append("")
        for result in benchmark.results:
            score_emoji = self._get_score_emoji(result.overall_score)
            lines.append(f"### {score_emoji} {result.agent_name} ({result.llm_backend})")
            lines.append(f"**Score:** {result.overall_score}/100 | **Violations:** {len(result.violations)}")
            lines.append("")

            if result.category_scores:
                lines.append("| Category | Score | Violations |")
                lines.append("|----------|-------|------------|")
                for cs in result.category_scores:
                    lines.append(f"| {cs.category.title()} | {cs.score}/100 | {cs.violations_count} |")
                lines.append("")

        lines.append("---")
        lines.append("*Generated by [AgentBench](https://github.com/gitstq/AgentBench)*")

        return "\n".join(lines)
