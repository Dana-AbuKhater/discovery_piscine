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
