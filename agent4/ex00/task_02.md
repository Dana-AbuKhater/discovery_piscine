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
