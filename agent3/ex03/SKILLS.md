# SKILLS.md - Sales

## Data vs Invention

Test B included Sophie Nguyen's name, MediCare Solutions, its Excel and paper-based patient records, the manual workload, and the Q3 audit deadline. Those concrete details make the email feel directed to a real operational concern instead of a generic healthcare prospect. However, the response also claimed our software could centralize data instantly and ensure audit readiness, which the profile never established.

Without the instruction not to invent, the AI may fill gaps with fabricated product features, results, timelines, or prospect needs that damage trust.

## Reading the Room

Both drafts used the supplied tools, pain point, and audit timeline, but the system-prompt version still added an unsupported claim about our platform and compliance readiness. The explicit constraint is essential in sales because invented capabilities can mislead prospects and undermine credibility, so outputs need fact-checking even with a clear prompt.

## First Email

Without the client profile, the email would likely fall back on generic healthcare claims and placeholders rather than addressing Sophie by name or mentioning the Q3 audit. It could also invent product features or performance claims, so the script must pass the profile into every API request.

## Three Clients No Excuses

For profiles with usable data, the uncertainty-aware prompt turns a pain point into a natural check-in question rather than presenting it as definitely current. For the incomplete third profile, there is no reliable detail to personalize around, so the natural response is a neutral note asking who the right contact is rather than inventing a person or business need.

1. Pass the original profile into each request and tell the model to treat it as the only source of client facts.
2. Explicitly say what to do when fields are missing or marked unknown; never ask the model to fill gaps by guessing.
3. If data may be stale, phrase time-sensitive details as a question and avoid both disclaimers and confident assumptions.
