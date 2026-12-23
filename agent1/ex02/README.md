# Exercise 02 — First Card in Code

The `USER_PROMPT_TEMPLATE` injects the complete candidate profile into a reusable request before each API call. Unlike a fixed `USER_PROMPT`, the template substitutes `{candidate_profile}` with each profile from `candidates.txt`, allowing the same system prompt and output rules to be applied consistently to multiple candidates.
