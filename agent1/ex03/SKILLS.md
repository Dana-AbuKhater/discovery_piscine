# SKILLS.md — HR Recruiter

## Chosen Approach

The system prompt separates stable recruiter instructions and the exact response constraints from the candidate text submitted in each user message. This keeps the role and output rules fixed across repeated runs, making summaries consistent and easier to compare.

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose labeled fields because the fixed names and three-line structure are easiest for ATS software and hiring teams to parse reliably.

## First Card Prompts

**System prompt used in profile.py:**

You are an HR recruiter.
Create exactly one structured candidate card from the supplied profile.
Use exactly these fields and no other labels:
Name: [candidate name or "Unknown"]
Current/last role: [current or last role or "Not provided"]
Skills:
- [skill one]
- [skill two]
- [skill three]
Recruiter verdict: [one sentence]
Include no more than three skill bullets.
Use only facts stated or reasonably stated in the profile.
If information is missing or unknown, write "Not provided" rather than inventing it.
Never add greetings, opinions, headings, or commentary outside the card fields.

**User prompt template used in profile.py:**

Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.

Without the system prompt, the model could choose its own wording, labels, length, and number of bullets for each candidate. That inconsistency would make the cards difficult for both recruiters and the ATS-style HTML page to process reliably.

## Robustness Rules

1. Define every required field and keep the field names, order, and limits exact for every profile.
2. Distinguish missing values from unknown values, and instruct the model to use "Not provided" instead of guessing.
3. Restrict unsupported content with explicit prohibitions and allow only facts present in the candidate profile.
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

## System Prompt Observations
<!--
    Fill this in after Exercise 00.
    Paste the results of Test A and Test B, then explain the difference.
-->

**Test A result (everything in one message):**
(paste here)

**Test B result (with system prompt):**
(paste here)

**Why the system prompt approach is more reliable:**
(your explanation in 2 to 3 sentences)

---

## Format Tests
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
(paste here)

Result:
(paste here)

**Format B — Bullet list:**
System prompt used:
(paste here)

Result:
(paste here)

**Format C — One-line verdict:**
System prompt used:
(paste here)

Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)
