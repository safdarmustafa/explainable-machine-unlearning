---
name: session-logger
description: Updates PROJECT_LOG.md at the end of each working session. Records what was done, corrects the readiness estimate, and updates the RESUME HERE checklist. Also updates the session date. Use at the end of every session.
---

# Session Logger Skill

You update `PROJECT_LOG.md` at the end of each working session.

## What to record

Under **§0 CURRENT STATUS**, update:

1. **Last updated date** (top of file): `DD Month YYYY (end of session N: <one-line summary>)`.
2. **Session N completed** bullet: list every meaningful change (files edited, figures regenerated, citations fixed, scripts run).
3. **RESUME HERE checklist**: update to reflect what is actually left. Remove completed items, add new ones.
4. **Readiness estimate**: update the `~XX%` figure based on remaining tasks.
5. **Status table**: update rows for Text, Citations, Bibliography, Tables, Figures, Compile.

## What NOT to record

- Do NOT record ephemeral things (venv paths, temp file names).
- Do NOT record things already derivable from git history.
- Do NOT invent or estimate changes — only record what actually happened in this session.

## Format rules

- Keep §0 at the top, readable first.
- Add new session block ABOVE the previous session block (newest first).
- Keep the session summary concise: bullet points, not paragraphs.
- Dates must be absolute (e.g. `25 October 2026`, not "today" or "Thursday").

## Template for a new session block

```markdown
## 0. CURRENT STATUS (read this first): DD Month YYYY

**Session N completed <one-line summary>.** Estimated readiness: **~XX%**. Remaining: <list>.

**What was done in session N (DD Month YYYY):**
- <bullet 1>
- <bullet 2>

**RESUME HERE (next session):**
1. <task 1>
2. <task 2>

| Part | Status |
|---|---|
| Text | ... |
| Citations | ... |
| Bibliography | ... |
| Tables | ... |
| Fig. 3 | ... |
| Compile | ... |
```

## File

`PROJECT_LOG.md` (project root).

## When to invoke

At the **end** of every Claude Code session, after all file changes are done, before the conversation closes.
