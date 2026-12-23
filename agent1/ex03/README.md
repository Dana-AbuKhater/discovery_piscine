# Exercise 03 — Three Profiles, One Format

## Format Robustness

The third candidate broke the first labeled run because every useful field was unknown or missing: name, role, experience, and skills. The initial response was effectively blank, so I tightened the labeled prompt to require exact fallback text.

I handled it by requiring `Unknown` or `Not provided` for missing labeled fields and a clear "not provided" statement in the prose format. The prompts also explicitly prohibit inference, unsupported facts, and extra field labels.

For the prose version, I removed field names and bullet points and required two to four plain sentences. The first sentence identifies the name and role, the middle summarizes up to three skills, and the final sentence gives the recruiter verdict.
