# English-Arabic Study Notes Adapter

## Task Name
English-Arabic Study Notes Adapter

## Context
When I study, I sometimes need to understand notes written in English or Arabic and review them in the other language. I want a tool that translates and adapts the notes clearly while preserving the original meaning and useful technical vocabulary.

## Input
- The notes or passage to translate.
- The source and target language: English or Arabic.
- Optional terms or phrases that should remain in the original language or appear in both languages.

## Expected Output
Return the notes in the requested target language, preserving headings, lists, and the original order. Keep the translation concise and natural, and include important technical terms in the source language in parentheses on first use when helpful.

## Constraints
- Preserve the meaning and all important details; do not add facts, examples, or explanations that are not in the input.
- Keep code, formulas, file names, and command-line snippets unchanged.
- Preserve the source structure where practical, including headings and bullet lists.
- Use clear language suitable for study notes, not a word-for-word translation that sounds unnatural.
- If the requested source or target language is unclear, ask before translating.

## Example
**Input:**

Source language: English  
Target language: Arabic

```text
## Variables
- A variable stores a value that a program can use later.
- Example: `score = 10`
```

**Ideal output:**

```text
## المتغيرات
- يخزّن المتغير قيمة يمكن للبرنامج استخدامها لاحقًا.
- مثال: `score = 10`
```

---
## Tool 02

**Prompt used to generate tool_02.py:**

```text
Generate a Python 3 script named tool_02.py from this task specification. Ask for source and target language (English/Arabic), then accept multi-line study notes pasted in the terminal. Use a system prompt that preserves meaning, headings, lists, code, formulas and file names; translates naturally; adds no information; and returns only the adapted notes. Send one request to Groq using GROQ_API_KEY from a .env file in this folder or any parent. Print the result and safely inject escaped text between TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END in dashboard/index.html, preserving markers so reruns work. If no dashboard exists, create a minimal one with placeholders for both tools. Validate language choices and non-empty input, handle missing keys and API errors explicitly, and use only the Python standard library.
```

**How this prompt differed from the one you wrote in Exercise 01 and why:**

This prompt specifies the two language inputs, multi-line note collection, translation-preservation rules, and the target output card instead of leaving input handling implicit. It also names edge cases such as invalid language choices and missing dashboard markers so the script can fail clearly rather than silently produce an incomplete result.

**How this tool complements the first one in your daily life (2 sentences):**

The first tool helps me understand and fix Python issues, while this one helps me review course material in either English or Arabic. Together, they support both solving programming exercises and understanding the notes I use to study.
