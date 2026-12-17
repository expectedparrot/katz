---
name: research-session
description: Explain a paper, explore a research question, elicit preferences in chat or a survey, choose models and investigations, and resume a saved discussion.
---

# Work through a paper together

Use `katz session brief` for the canonical path, section IDs, goals, open
questions and latest review coverage. Use `--history` to understand earlier
decisions. Read the relevant passages with `katz paper section ID` or the
canonical file. Distinguish what the authors claim, what the evidence shows,
and what remains uncertain. Refer to the actual equation, figure or passage.

For example, a researcher might want to understand why a result changes
after controls. Explain the specifications side by side. Ask whether to
inspect sample composition or the estimation code. Record the reply.

```bash
katz session set --mode discuss --goal "Understand the change in Table 3" \
  --focus "Sample composition" --avoid "Style"
katz session explore "Which observations drop out in column 3?"
katz session explore "Why are baseline wages missing?" --parent ID
katz session update ID --note "Need the appendix" --state parked
katz next
```

Use `active` to resume and `done` to record a conclusion. A question may
link to a draft with `--issue ID`. Keep paper decisions in the session.
Only save reusable defaults with `katz session profile` at the researcher's
request. Never infer spending authority from a preference.

## Elicit complex preferences

Offer `katz session survey --topic "Question grounded in this paper"` and
repeat `--topic` as needed. It returns a local EDSL Survey, an ID and the
questions. Use available host controls or chat. When a compatible EDSL
user-input adapter is already connected, it can present the saved Survey.
Only use the actual submitted answers. A cancellation, skip, or timeout
does not supply an answer. Never send the survey to simulated respondents.

Use the six question names as keys in a separate JSON file. Use labels,
including an array for focus and a string for model_count. If using a host
receipt, preserve it and extract only its completed answers into that file.
Record with `katz session answer ID --input answers.json`. For partial
preferences use `katz session set` with only the agreed fields.

## Review when requested

Use `--mode review` for checkpoints or `--mode auto` when delegated.
Explain which spotters fit the goals. Record the selection with repeated
`--spotter` and `--model` flags. Use `--model-count` for a preference
while names are undecided. An optional `--section ID` restricts section
checks. Holistic checks still see the full paper. Follow `katz next`.
Inspect scope and cost and get approval before paid work.

After auditing and ingesting, review `katz issue clusters`. Present the
strongest leads and remaining uncertainty. Use `katz session set
--investigate ID` for the researcher's choices. Repeat the flag or use
`all`. Leave other drafts intact. Offer further exploration, requested
output, `--mode report` for a referee report, or `--mode pause`.
