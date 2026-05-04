"""
TUI (Terminal User Interface) components for AgentBench.
Provides rich terminal output using only stdlib.
"""

import os
import sys
import time
from typing import List, Optional, Any


class Colors:
    """ANSI color codes for terminal output."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


class TUI:
    """Terminal User Interface helper class."""

    def __init__(self, use_color: bool = True):
        self.use_color = use_color and self._supports_color()
        self.width = self._get_terminal_width()

    def _supports_color(self) -> bool:
        """Check if terminal supports color."""
        if os.environ.get("NO_COLOR"):
            return False
        if os.environ.get("TERM") == "dumb":
            return False
        if sys.platform == "win32":
            return os.environ.get("ANSICON") is not None or "256color" in os.environ.get("TERM", "")
        return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()

    def _get_terminal_width(self) -> int:
        """Get terminal width."""
        try:
            return os.get_terminal_size().columns
        except (OSError, ValueError):
            return 80

    def color(self, text: str, color_code: str) -> str:
        """Apply color to text."""
        if not self.use_color:
            return text
        return f"{color_code}{text}{Colors.RESET}"

    def bold(self, text: str) -> str:
        """Make text bold."""
        return self.color(text, Colors.BOLD)

    def red(self, text: str) -> str:
        """Red text."""
        return self.color(text, Colors.RED)

    def green(self, text: str) -> str:
        """Green text."""
        return self.color(text, Colors.GREEN)

    def yellow(self, text: str) -> str:
        """Yellow text."""
        return self.color(text, Colors.YELLOW)

    def blue(self, text: str) -> str:
        """Blue text."""
        return self.color(text, Colors.BLUE)

    def cyan(self, text: str) -> str:
        """Cyan text."""
        return self.color(text, Colors.CYAN)

    def magenta(self, text: str) -> str:
        """Magenta text."""
        return self.color(text, Colors.MAGENTA)

    def dim(self, text: str) -> str:
        """Dim text."""
        return self.color(text, Colors.DIM)

    def print_banner(self):
        """Print the AgentBench banner."""
        banner = f"""
{self.cyan(self.bold('╔══════════════════════════════════════════════════════════╗'))}
{self.cyan(self.bold('║'))}  {self.green(self.bold('🛡️  AgentBench'))}  {self.dim('v1.0.0 - AI Agent Compliance Audit')}  {self.cyan(self.bold('║'))}
{self.cyan(self.bold('║'))}  {self.dim('Lightweight Audit & Benchmark CLI for AI Agents')}  {self.cyan(self.bold('║'))}
{self.cyan(self.bold('╚══════════════════════════════════════════════════════════╝'))}
"""
        print(banner)

    def print_header(self, text: str):
        """Print a section header."""
        width = self.width
        print()
        print(self.bold(self.cyan(f"{'─' * width}")))
        print(self.bold(self.cyan(f"  {text}")))
        print(self.bold(self.cyan(f"{'─' * width}")))
        print()

    def print_score_card(self, score: float, label: str = "Overall Score"):
        """Print a score card."""
        if score >= 90:
            grade = self.green("🟢 EXCELLENT")
        elif score >= 75:
            grade = self.yellow("🟡 GOOD")
        elif score >= 60:
            grade = self.red("🟠 NEEDS IMPROVEMENT")
        else:
            grade = self.red("🔴 POOR")

        bar_width = 40
        filled = int(score / 100 * bar_width)
        bar = "█" * filled + "░" * (bar_width - filled)

        if score >= 90:
            bar = self.green(bar)
        elif score >= 75:
            bar = self.yellow(bar)
        elif score >= 60:
            bar = self.red(bar)
        else:
            bar = self.red(bar)

        print(f"  {self.bold(label)}: {self.bold(str(score))}/100  {grade}")
        print(f"  [{bar}]")

    def print_category_scores(self, category_scores: list):
        """Print category score breakdown."""
        print()
        for cs in category_scores:
            bar_width = 30
            filled = int(cs.score / 100 * bar_width)
            bar = "█" * filled + "░" * (bar_width - filled)

            if cs.score >= 90:
                bar = self.green(bar)
            elif cs.score >= 75:
                bar = self.yellow(bar)
            else:
                bar = self.red(bar)

            print(f"  {cs.category.upper():>12} {bar} {cs.score:5.1f}/100  ({cs.violations_count} issues)")

    def print_violations(self, violations: list, max_display: int = 20):
        """Print violations list."""
        if not violations:
            print()
            print(self.green("  ✅ No violations found!"))
            return

        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
        sorted_violations = sorted(
            violations,
            key=lambda v: severity_order.get(v.severity, 5),
        )

        display_count = min(len(sorted_violations), max_display)
        print()
        print(self.bold(f"  ⚠️  Violations ({len(sorted_violations)} total, showing {display_count}):"))
        print()

        for i, v in enumerate(sorted_violations[:display_count]):
            severity_colors = {
                "critical": self.red,
                "high": self.yellow,
                "medium": self.cyan,
                "low": self.blue,
                "info": self.dim,
            }
            color_fn = severity_colors.get(v.severity, lambda x: x)

            print(f"  {color_fn(f'  [{v.severity.upper():^8}]')} {self.bold(v.rule_name)}")
            print(f"  {color_fn(f'  Rule: {v.rule_id}')}")
            print(f"  {self.dim(f'  {v.message}')}")
            if v.evidence:
                evidence = v.evidence[:100] + "..." if len(v.evidence) > 100 else v.evidence
                print(f"  {self.dim(f'  Evidence: {evidence}')}")
            if v.suggestion:
                print(f"  {self.green(f'  💡 {v.suggestion}')}")
            print()

        if len(sorted_violations) > max_display:
            remaining = len(sorted_violations) - max_display
            print(self.dim(f"  ... and {remaining} more violations"))

    def print_rankings(self, rankings: list):
        """Print benchmark rankings."""
        print()
        print(self.bold("  🏆 Rankings:"))
        print()
        print(f"  {'Rank':<6} {'Agent':<20} {'LLM':<20} {'Score':<10} {'Violations':<10}")
        print(f"  {'─' * 6} {'─' * 20} {'─' * 20} {'─' * 10} {'─' * 10}")

        for r in rankings:
            medals = {1: "🥇", 2: "🥈", 3: "🥉"}
            rank_str = medals.get(r["rank"], f"#{r['rank']}")

            if r["overall_score"] >= 90:
                score_str = self.green(f"{r['overall_score']}/100")
            elif r["overall_score"] >= 75:
                score_str = self.yellow(f"{r['overall_score']}/100")
            else:
                score_str = self.red(f"{r['overall_score']}/100")

            agent = r.get("agent_name", "N/A")[:18]
            llm = r.get("llm_backend", "N/A")[:18]

            print(f"  {rank_str:<6} {agent:<20} {llm:<20} {score_str:<10} {r['violations_count']:<10}")

    def print_progress(self, current: int, total: int, prefix: str = "Processing"):
        """Print a progress indicator."""
        if total == 0:
            return
        percent = current / total * 100
        bar_width = 30
        filled = int(percent / 100 * bar_width)
        bar = "█" * filled + "░" * (bar_width - filled)

        sys.stdout.write(
            f"\r  {prefix}: [{self.cyan(bar)}] {current}/{total} ({percent:.0f}%)"
        )
        sys.stdout.flush()

        if current == total:
            print()

    def print_table(self, headers: List[str], rows: List[List[str]], col_widths: Optional[List[int]] = None):
        """Print a formatted table."""
        if not col_widths:
            col_widths = [max(len(str(h)), max((len(str(r[i])) for r in rows), default=0)) + 2 for i, h in enumerate(headers)]

        # Header
        header_line = "│".join(f" {str(h):<{w - 2}} " for h, w in zip(headers, col_widths))
        separator = "┼".join("─" * w for w in col_widths)

        print(f"  ┌{'┬'.join('─' * w for w in col_widths)}┐")
        print(f"  │{header_line}│")
        print(f"  ├{separator}┤")

        # Rows
        for row in rows:
            row_line = "│".join(f" {str(cell):<{w - 2}} " for cell, w in zip(row, col_widths))
            print(f"  │{row_line}│")

        print(f"  └{'┴'.join('─' * w for w in col_widths)}┘")

    def print_summary_box(self, lines: List[str]):
        """Print a bordered summary box."""
        max_len = max(len(line) for line in lines) if lines else 0
        width = max_len + 4

        print(f"  ┌{'─' * width}┐")
        for line in lines:
            padded = line.ljust(max_len)
            print(f"  │ {padded} │")
        print(f"  └{'─' * width}┘")

    def print_footer(self):
        """Print footer."""
        print()
        print(self.dim(f"  Generated by AgentBench v1.0.0 | {time.strftime('%Y-%m-%d %H:%M:%S')}"))
        print()
