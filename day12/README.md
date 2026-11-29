# Day 12 — MITRE ATT&CK Log Tagger

`attack_tagger.sh` scans an authentication log for four text patterns and prints the number of matching lines for each associated ATT&CK technique and tactic:

- Failed-password lines → T1110.001, Password Guessing
- Accepted-password lines → T1078, Valid Accounts
- `sudo` command lines → T1548.003, Sudo and Sudo Caching
- New-user account lines → T1136.001, Create Account: Local Account

## Usage

```bash
./attack_tagger.sh auth_sample.log
```

The log path is optional; if omitted, the script reads `auth_sample.log` in the current directory.

## Scope and limits

This is a lightweight training helper. It counts lines that match text patterns; it does not parse structured events, correlate activity, or determine whether a match is malicious. ATT&CK tags are investigation leads, not incident verdicts. Use only fictional lab logs with this exercise.
