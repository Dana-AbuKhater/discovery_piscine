# Exercise 01 — Format as a Constraint

## Format Tests

**Format A — Labeled fields**

System prompt:

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:

PROFILE: Sophie Bernard has three years of experience managing a support team at a SaaS startup.
STRENGTHS: She brings conflict resolution, team coordination, CRM expertise, and fluent English.
WATCH OUT: Her strategic experience is limited and should be assessed.

**Format B — Bullet list**

System prompt:

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:

- Sophie Bernard has three years of experience managing a support team of six at a SaaS startup.
- Her strengths include conflict resolution, team coordination, CRM tools, and fluent English.
- Her strategic experience is not yet established.

**Format C — One-line verdict**

System prompt:

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:

SHORTLIST: Sophie Bernard has relevant support leadership experience and strong customer and CRM skills.

I recommend the labeled-fields format because it provides a consistent, ATS-friendly structure while preserving distinct profile, strength, and risk information. The bullets are readable but less predictable to parse, and the one-line verdict omits useful candidate detail.
