# Python Error Explainer

## Task Name
Python Error Explainer

## Context
When I work on Python coursework, I sometimes encounter an error or unexpected result that is difficult to understand from the traceback alone. I want a tool that helps me identify the likely cause and learn how to make a focused fix.

## Input
- The relevant Python code, preferably as a short reproducible snippet.
- The complete traceback or a description of the unexpected behavior.
- The expected behavior, if it is not clear from the code.
- The Python version or environment, when relevant.

## Expected Output
Provide a concise explanation in plain language, identify the likely cause, and show the smallest relevant corrected code snippet. End with one or two steps I can use to verify the fix; use bullets and keep the response under 250 words unless more detail is needed.

## Constraints
- Use only the code, error, and context provided; do not assume unseen files or behavior.
- Do not rewrite the whole exercise when a small fix is enough.
- Explain why the fix works so I can learn from it.
- If the available information is insufficient or there are multiple plausible causes, say so and ask for the missing detail instead of presenting a guess as certain.
- Never include secrets or request credentials.

## Example
**Input:**

```python
number = int(input("Number: "))
print(10 / number)
```

Error: `ZeroDivisionError: division by zero` when I enter `0`. I want the program to ask for a non-zero number.

**Ideal output:**

The error occurs because the program divides by `number` even when its value is `0`. Check the value before dividing:

```python
if number == 0:
    print("Please enter a non-zero number.")
else:
    print(10 / number)
```

Try entering `0` and then a non-zero number to verify both paths.

---
## Tool 01

**Prompt used to generate tool_01.py:**

```text
Generate a Python 3 script named tool_01.py based on this task specification. Ask me to paste a Python code snippet and traceback/observed behavior, then ask for expected behavior. Send one request to the Groq chat-completions API using GROQ_API_KEY loaded from a .env file in this folder or any parent folder. Use a patient tutor system prompt: explain the likely cause, give the smallest useful fix, explain why it works, and give verification steps; stay under 250 words, do not invent missing context, and state uncertainty or ask for missing details when necessary. Print the result and inject it safely as escaped text between TOOL_01_OUTPUT_START and TOOL_01_OUTPUT_END markers in dashboard/index.html, preserving the markers so reruns work. Handle missing keys and API errors explicitly. Use only Python's standard library.
```

**What you had to fix and how many iterations it took:**

The Exercise 01 version generates a local dashboard placeholder when none exists; the Exercise 03 version instead expects the complete dashboard and checks for its output markers. Both versions use HTML escaping and were syntax-checked, but neither has been tested with a live Groq request yet, so the final API iteration count remains to be recorded after a live run.

**Why this tool is useful for you specifically (2 sentences):**

It helps me understand Python errors instead of only copying a fix, which is useful while working through coursework. By showing a minimal change and a way to verify it, the tool lets me keep ownership of the exercise and learn from each bug.

## Dashboard

**Prompt used to generate the dashboard design:**

```text
Create a complete responsive personal AI toolkit dashboard in dashboard/index.html with a separate dashboard/style.css. Use Dana as the name and describe the toolkit as helping with Python coursework and bilingual study notes. Use a clean study-workbench look: deep navy header, teal accent, light neutral page background, readable typography, a centered max-width layout, and accessible responsive cards. Show a SKILLS.md collection with Journalist (clear, curious science reporting), HR Recruiter (ATS-oriented structured candidate summaries), Communications (scannable job postings with an engaging voice), Sales (personalized outreach), Python Error Explainer, and English-Arabic Study Notes Adapter; give each a one-line description. Add two tool cards with name and short description. In Tool 01's output area, include the exact comment markers <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->. In Tool 02's output area, include <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END -->. Keep these markers intact and do not add JavaScript.
```

**Final reflection:**

This week I built a set of AI workflows by defining personas, choosing output formats, and connecting instructions with real input. The personal tools apply those ideas to two tasks I selected from my study routine. I was surprised by how much clearer the desired result becomes when I specify both what the tool should do and what it must not do. The Python helper is designed to explain a focused fix, while the notes adapter preserves study material across English and Arabic. I can use the tools when coursework errors slow me down or when I need to review material in another language. The dashboard puts the tools and the prompt specifications in one place. I now think of an agent as software that uses defined instructions and input to take an action and produce a useful result.
