#!/bin/bash
ROOT="${1:-$HOME/cyber-bootcamp}"
OUT="$ROOT/README.md"

{
  echo "# SOC Analyst Bootcamp — Portfolio"
  echo
  echo "Hands-on work from a 30-day cybersecurity bootcamp. All data is fictional."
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
