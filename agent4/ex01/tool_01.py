"""Explain Python errors and suggest small, learning-focused fixes."""

import html
import json
import os
import sys
import urllib.error
import urllib.request


GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "llama-3.3-70b-versatile"
MAX_TOKENS = 700
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
START_MARKER = "<!-- TOOL_01_OUTPUT_START -->"
END_MARKER = "<!-- TOOL_01_OUTPUT_END -->"

SYSTEM_PROMPT = """
You are a patient Python tutor helping a learner understand coursework errors.
Explain the most likely cause in plain language and provide the smallest useful fix.
Use only the code, traceback, and expected behavior supplied by the user.
Do not rewrite the entire exercise when a focused change is sufficient.
Explain why the fix works and finish with one or two verification steps.
Keep the answer under 250 words. If the details are insufficient or multiple causes
are plausible, say what is uncertain and ask for the missing information.
Never claim certainty without evidence and never ask for credentials or secrets.
"""

FALLBACK_DASHBOARD = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>My AI Toolkit</title></head>
<body>
    <main>
        <h1>My AI Toolkit</h1>
        <section>
            <h2>Python Error Explainer</h2>
            <div>
                <!-- TOOL_01_OUTPUT_START -->
                <p>Run tool_01.py to see output here.</p>
                <!-- TOOL_01_OUTPUT_END -->
            </div>
        </section>
        <section>
            <h2>English-Arabic Study Notes Adapter</h2>
            <div>
                <!-- TOOL_02_OUTPUT_START -->
                <p>Run tool_02.py to see output here.</p>
                <!-- TOOL_02_OUTPUT_END -->
            </div>
        </section>
    </main>
</body>
</html>
"""


def load_env():
    current = SCRIPT_DIR
    while True:
        env_file = os.path.join(current, ".env")
        if os.path.isfile(env_file):
            with open(env_file, "r", encoding="utf-8") as source:
                for line in source:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    key, value = line.split("=", 1)
                    os.environ.setdefault(key.strip(), value.strip())
            return
        parent = os.path.dirname(current)
        if parent == current:
            break
        current = parent
    print("[ERROR] .env file not found in this folder or any parent folder.")
    sys.exit(1)


def get_api_key():
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print("[ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        sys.exit(1)
    return key


def call_ai(user_prompt):
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": 0.3,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")
    request = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": "Bearer " + get_api_key(),
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        print("[ERROR] Groq returned HTTP {}: {}".format(error.code, details))
        sys.exit(1)
    except urllib.error.URLError as error:
        print("[ERROR] Could not connect to Groq: {}".format(error.reason))
        sys.exit(1)


def read_multiline(label):
    print(label)
    print("(Paste text; press Enter twice on an empty line to finish.)")
    lines = []
    previous_line_was_empty = False
    while True:
        try:
            line = input()
        except EOFError:
            break
        if not line:
            if previous_line_was_empty:
                break
            previous_line_was_empty = True
        else:
            previous_line_was_empty = False
        lines.append(line)
    return "\n".join(lines).strip()


def ensure_dashboard():
    os.makedirs(os.path.dirname(DASHBOARD_FILE), exist_ok=True)
    if not os.path.exists(DASHBOARD_FILE):
        with open(DASHBOARD_FILE, "w", encoding="utf-8") as dashboard:
            dashboard.write(FALLBACK_DASHBOARD)


def inject_into_dashboard(content):
    ensure_dashboard()
    with open(DASHBOARD_FILE, "r", encoding="utf-8") as dashboard:
        page = dashboard.read()
    start = page.find(START_MARKER)
    end = page.find(END_MARKER, start + len(START_MARKER))
    if start < 0 or end < 0:
        print("[ERROR] Tool 01 output markers are missing from {}.".format(DASHBOARD_FILE))
        sys.exit(1)

    fragments = []
    for line in content.splitlines():
        if line.strip():
            fragments.append("<p dir=\"auto\">{}</p>".format(html.escape(line.strip())))
        else:
            fragments.append("<br>")
    replacement = START_MARKER + "\n" + "\n".join(fragments) + "\n" + END_MARKER
    page = page[:start] + replacement + page[end + len(END_MARKER):]
    with open(DASHBOARD_FILE, "w", encoding="utf-8") as dashboard:
        dashboard.write(page)
    print("Output added to '{}'.".format(DASHBOARD_FILE))


def main():
    code = read_multiline("Paste the relevant Python code:")
    if not code:
        print("[ERROR] Python code is required.")
        sys.exit(1)
    traceback = read_multiline("Paste the traceback or describe the unexpected result:")
    expected = input("What did you expect the code to do? (optional): ").strip()
    user_prompt = (
        "Review this Python coursework issue. Explain the likely cause, provide the "
        "smallest useful fix, explain it, and give verification steps. Do not assume "
        "details not provided.\n\n"
        "Python code:\n{}\n\n"
        "Traceback or observed behavior:\n{}\n\n"
        "Expected behavior:\n{}".format(code, traceback or "(not provided)", expected or "(not provided)")
    )
    load_env()
    result = call_ai(user_prompt)
    print("\n" + result + "\n")
    inject_into_dashboard(result)


if __name__ == "__main__":
    main()
