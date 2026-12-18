#!/usr/bin/env python3
"""Python runner and input validator for sal-qbr-executive-business-review."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "366",
  "slug": "sal-qbr-executive-business-review",
  "title": "Running Executive Quarterly Business Reviews (QBRs) That Prove Value",
  "description": "Prepares and delivers executive-level Quarterly Business Reviews (QBRs) focused on realized ROI, strategic alignment, adoption gaps, and mutual growth roadmaps.",
  "category": "Sales, CRM & Customer Success",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Baseline & Realized ROI Data",
      "detail": "Original business case targets compared against actual product outcomes achieved."
    },
    {
      "field": "Adoption & Benchmark Metrics",
      "detail": "Departmental adoption rates, top power users, and anonymized peer benchmarks."
    },
    {
      "field": "Support & Product Alignment",
      "detail": "Summary of resolved issues, upcoming relevant roadmap items, and open requests."
    },
    {
      "field": "Customer Strategic Initiatives",
      "detail": "Upcoming company goals, org changes, or expansion opportunities for next quarter."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Co-Design the Agenda with the Champion (T-10 Days)",
      "actions": [
        "Meet with the day-to-day Champion to align on executive priorities and validate the ROI numbers.",
        "Send the final agenda and pre-read 48 hours before the meeting to lock Executive Sponsor attendance."
      ]
    },
    {
      "stepTitle": "Lead with Quantified Value Realized",
      "actions": [
        "Open with a 1-slide Executive Scorecard comparing contracted success metrics against actual realized impact.",
        "Highlight 1-2 concrete internal wins or team stories that prove adoption."
      ]
    },
    {
      "stepTitle": "Present Insights, Benchmarks, and Friction Points",
      "actions": [
        "Show where the customer outperforms or lags industry peers to spark constructive discussion.",
        "Address any lingering support or adoption friction transparently alongside the remediation owner."
      ]
    },
    {
      "stepTitle": "Align on Next-Quarter Roadmap and Expansion",
      "actions": [
        "Preview only the 2-3 upcoming product capabilities directly tied to their stated goals.",
        "Propose a mutual 90-day success plan including under-adopted workflows or new team rollouts."
      ]
    },
    {
      "stepTitle": "Document Commitments and Executive Follow-Up",
      "actions": [
        "Send a concise executive summary within 24 hours capturing agreed 90-day priorities, owners, and dates.",
        "Log updated executive sentiment, strategic initiatives, and expansion pipeline in CRM."
      ]
    }
  ],
  "rules": [
    "QBR Time Allocation: 10% Relationship/Context, 25% Value Proved, 25% Insights/Benchmarks, 40% Forward Strategy & Mutual Plan.",
    "Pre-Read Rule: Send data tables and ticket summaries 48 hours ahead so live time is spent on decisions.",
    "Executive Sponsor Attendance Gate: Reschedule or convert to a working session if the decision-maker cancels."
  ],
  "pitfalls": [
    "Showing 25 slides of raw login charts and closed support tickets while the VP checks their phone.",
    "Springing surprise upsell pitches without first proving realized value on the current contract.",
    "Ending the QBR with no documented next-quarter commitments or owners."
  ],
  "checklist": [
    "Executive QBR deck (8-12 slides max) anchored to realized ROI and peer benchmarks.",
    "Pre-QBR Champion alignment notes and 48-hour pre-read email.",
    "Mutual 90-Day Success Plan with named customer and vendor owners.",
    "24-hour post-QBR executive summary and CRM strategic update."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
