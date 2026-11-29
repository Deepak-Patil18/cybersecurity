# Mock Interview Notes

## Practice plan

Run a 30-minute mock interview. Answer aloud, keep most responses to 1–2 minutes, and ask for clarification when a scenario is underspecified.

1. **Introduction (2 minutes):** Give a concise overview of your cybersecurity training and the entry-level SOC role you are targeting.
2. **Project walkthrough (8 minutes):** Explain the fictional SOC shift simulation, your triage decisions, and how you prioritized P1 alerts.
3. **Technical scenarios (12 minutes):** Practice alert triage, indicator enrichment, escalation, handover, and safe automation.
4. **Behavioral questions (5 minutes):** Use STAR (Situation, Task, Action, Result) for a project challenge and a lesson learned.
5. **Questions and reflection (3 minutes):** Ask the interviewer one role or team question; write down one answer to improve.

## Project points to rehearse

- **Day 28 shift simulation:** Triaged 12 fictional alerts; scored 36/36; identified three P1 alerts, five benign closures, and one case needing confirmation.
- **Incident linkage:** Explain why Q-04 and Q-11 connect to open Ticket 5001, while Q-05 is a separate suspected compromise based on the supplied evidence.
- **Automation guardrails:** Describe the Day 26 Python playbook, local threat-intelligence lookup, unknown-indicator review, and VIP auto-close guardrail. Clarify that the training script prints recommendations; it does not isolate hosts or block indicators.
- **Detection and investigation:** Choose one incident report, one detection rule, and one hunt report from the portfolio; explain the evidence, tool, result, and limitation for each.

## Questions to practice

- How would you prioritize a queue of 50 alerts?
- What evidence would make you escalate a successful remote logon after repeated failures?
- How do you distinguish approved automation from suspicious encoded PowerShell?
- What would you do when a high-impact cloud account is used from a familiar IP but authorization is unconfirmed?
- What belongs in an escalation note and a shift handover?
- How would you test an automated playbook and keep a human involved?
- Tell me about a mistake or uncertainty in a lab and what you learned from it.

## STAR story outline — use your own words

- **Situation:** A fictional lab alert or incident, with the relevant system and evidence.
- **Task:** Your analyst objective and constraints.
- **Action:** The steps you personally performed, tools used, and decisions made.
- **Result:** The documented outcome, what remained uncertain, and one lesson.

## Feedback after each practice run

| Date | Strong answer | Improve next time | Evidence or example to add | Follow-up practice |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Questions to ask the interviewer

- What does onboarding look like for a new Tier 1 analyst?
- Which SIEM, EDR, and ticketing tools does the team use?
- How does the team review alert quality and provide feedback to analysts?

*This document contains portfolio-based practice prompts only. Keep `stories.md` private if it includes personal or former-employer details.*
