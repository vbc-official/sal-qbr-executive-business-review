# Running Executive Quarterly Business Reviews (QBRs) That Prove Value (Tổ chức họp đánh giá kinh doanh hàng quý (QBR) chứng minh giá trị thực)

> **Category / Danh mục:** Sales, CRM & Customer Success | **Repository:** `vbc-official/sal-qbr-executive-business-review` | **License:** MIT

- **EN:** Prepares and delivers executive-level Quarterly Business Reviews (QBRs) focused on realized ROI, strategic alignment, adoption gaps, and mutual growth roadmaps.
- **VI:** **Tổ chức họp đánh giá kinh doanh hàng quý (QBR) chứng minh giá trị thực** - Chuẩn bị và điều phối các buổi QBR cấp điều hành tập trung vào ROI thực tế đã đạt được, mức độ gắn kết mục tiêu chiến lược, khoảng trống sử dụng và lộ trình mở rộng chung.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Running Executive Quarterly Business Reviews (QBRs) That Prove Value** (**Tổ chức họp đánh giá kinh doanh hàng quý (QBR) chứng minh giá trị thực**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Conducting quarterly or semi-annual strategic reviews with Tier 1 and Tier 2 enterprise customers.
- Re-engaging an Executive Sponsor ahead of a major renewal or multi-department expansion.
- Replacing low-attendance 'status update' calls with high-impact executive conversations.

**Sample Prompts (EN / VI):**
- *"Use `sal-qbr-executive-business-review` to execute Running Executive Quarterly Business Reviews (QBRs) That Prove Value for my current project."*
- *"Áp dụng skill `sal-qbr-executive-business-review` (Tổ chức họp đánh giá kinh doanh hàng quý (QBR) chứng minh giá trị thực) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Running Executive Quarterly Business Reviews (QBRs) That Prove Value."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- A QBR is forward-looking and outcome-focused; spend 25% on past value proved and 75% on upcoming business goals.
- Never use executive time to read off support ticket lists or basic usage stats they could read in an email.
- Co-create the agenda with the Champion 10 days prior so the Executive Sponsor sees their priorities reflected.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Baseline & Realized ROI Data** | Original business case targets compared against actual product outcomes achieved. |
| **Adoption & Benchmark Metrics** | Departmental adoption rates, top power users, and anonymized peer benchmarks. |
| **Support & Product Alignment** | Summary of resolved issues, upcoming relevant roadmap items, and open requests. |
| **Customer Strategic Initiatives** | Upcoming company goals, org changes, or expansion opportunities for next quarter. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Baseline & Realized ROI Data": "<Original business case targets compared against >",
  "Adoption & Benchmark Metrics": "<Departmental adoption rates, top power users, an>",
  "Support & Product Alignment": "<Summary of resolved issues, upcoming relevant ro>",
  "Customer Strategic Initiatives": "<Upcoming company goals, org changes, or expansio>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Co-Design the Agenda with the Champion (T-10 Days)
  - Meet with the day-to-day Champion to align on executive priorities and validate the ROI numbers.
  - Send the final agenda and pre-read 48 hours before the meeting to lock Executive Sponsor attendance.

### Step 2: Lead with Quantified Value Realized
  - Open with a 1-slide Executive Scorecard comparing contracted success metrics against actual realized impact.
  - Highlight 1-2 concrete internal wins or team stories that prove adoption.

### Step 3: Present Insights, Benchmarks, and Friction Points
  - Show where the customer outperforms or lags industry peers to spark constructive discussion.
  - Address any lingering support or adoption friction transparently alongside the remediation owner.

### Step 4: Align on Next-Quarter Roadmap and Expansion
  - Preview only the 2-3 upcoming product capabilities directly tied to their stated goals.
  - Propose a mutual 90-day success plan including under-adopted workflows or new team rollouts.

### Step 5: Document Commitments and Executive Follow-Up
  - Send a concise executive summary within 24 hours capturing agreed 90-day priorities, owners, and dates.
  - Log updated executive sentiment, strategic initiatives, and expansion pipeline in CRM.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- QBR Time Allocation: 10% Relationship/Context, 25% Value Proved, 25% Insights/Benchmarks, 40% Forward Strategy & Mutual Plan.
- Pre-Read Rule: Send data tables and ticket summaries 48 hours ahead so live time is spent on decisions.
- Executive Sponsor Attendance Gate: Reschedule or convert to a working session if the decision-maker cancels.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Showing 25 slides of raw login charts and closed support tickets while the VP checks their phone.
- [!] Springing surprise upsell pitches without first proving realized value on the current contract.
- [!] Ending the QBR with no documented next-quarter commitments or owners.

### Verification Checklist
- [ ] Executive QBR deck (8-12 slides max) anchored to realized ROI and peer benchmarks.
- [ ] Pre-QBR Champion alignment notes and 48-hour pre-read email.
- [ ] Mutual 90-Day Success Plan with named customer and vendor owners.
- [ ] 24-hour post-QBR executive summary and CRM strategic update.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sal-qbr-executive-business-review.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sal-qbr-executive-business-review` (Windows) or `~/.gemini/config/plugins/sal-qbr-executive-business-review` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sal-qbr-executive-business-review/` into `.agents/skills/sal-qbr-executive-business-review` or `.claude/skills/sal-qbr-executive-business-review`.

### Repository Layout / Cấu trúc tệp
```text
sal-qbr-executive-business-review/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sal-qbr-executive-business-review/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
