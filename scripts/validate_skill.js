#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
