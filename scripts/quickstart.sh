#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="366"
SKILL_SLUG="sal-qbr-executive-business-review"
REPO_URL="https://github.com/vbc-official/sal-qbr-executive-business-review.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Baseline & Realized ROI Data" "Original business case targets compared against actual product outcomes achieved."
  printf '  - %s: %s\n' "Adoption & Benchmark Metrics" "Departmental adoption rates, top power users, and anonymized peer benchmarks."
  printf '  - %s: %s\n' "Support & Product Alignment" "Summary of resolved issues, upcoming relevant roadmap items, and open requests."
  printf '  - %s: %s\n' "Customer Strategic Initiatives" "Upcoming company goals, org changes, or expansion opportunities for next quarter."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Executive QBR deck (8-12 slides max) anchored to realized ROI and peer benchmarks."
  printf '%s\n' "2. [ ] Pre-QBR Champion alignment notes and 48-hour pre-read email."
  printf '%s\n' "3. [ ] Mutual 90-Day Success Plan with named customer and vendor owners."
  printf '%s\n' "4. [ ] 24-hour post-QBR executive summary and CRM strategic update."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
