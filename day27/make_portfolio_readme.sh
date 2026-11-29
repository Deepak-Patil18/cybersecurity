#!/bin/bash
# Builds the root portfolio README from Git-tracked dayNN files.
# Usage: ./day27/make_portfolio_readme.sh [project-folder]
ROOT="${1:-$HOME/cyber-bootcamp}"
OUT="$ROOT/README.md"

{
  echo "# SOC Analyst Bootcamp — Portfolio"
  echo
  echo "Hands-on work from a 30-day cybersecurity bootcamp. All data is fictional."
  echo
  echo "## Featured work"
  echo
  echo "- [Day 14 — Incident Report 2001](day14/INCIDENT_REPORT_2001.md)"
  echo "- [Day 19 — Incident Report 6001](day19/INCIDENT_REPORT_6001.md)"
  echo "- [Day 20 — Detection rules](day20/rules/)"
  echo "- [Day 21 — Incident Report 5001](day21/INCIDENT_REPORT_5001.md)"
  echo "- [Day 23 — Cloud Security Report 7001](day23/CLOUD_REPORT_7001.md)"
  echo
  echo "| Day | Reports and notes | Scripts and tools | Files |"
  echo "|-----|-------------------|-------------------|-------|"

  for name in $(git -C "$ROOT" ls-files | cut -d/ -f1 | grep -E '^day[0-9]+' | sort -Vu); do
    files=$(git -C "$ROOT" ls-files --cached -- "$name/")
    reports=$(printf '%s\n' "$files" | awk -F/ '$NF ~ /\.md$/ {if(s)s=s", "; s=s $NF} END{print s}')
    tools=$(printf '%s\n' "$files" | awk -F/ '$NF ~ /\.(py|sh|yar|rules|yml)$/ {sub(/^[^/]+\//,""); if(s)s=s", "; s=s $0} END{print s}')
    count=$(printf '%s\n' "$files" | awk 'NF{n++} END{print n+0}')
    printf '| %s | %s | %s | %s |\n' "$name" "${reports:-—}" "${tools:-—}" "$count"
  done

  echo
  echo "## Skills shown"
  echo "Networking, operating systems, SIEM, detection engineering, incident response, threat hunting, and vulnerability prioritization."
} > "$OUT"

echo "Wrote $OUT"
