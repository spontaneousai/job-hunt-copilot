---
name: job-hunt-copilot
description: Tailor resumes and cover letters to a job description, reframe project stories, prepare interview pitches, maintain a job-search evidence library, and run mock interviews. Use for job applications, resume review, JD analysis, project storytelling, and interview practice in Chinese or English.
---

# Job Hunt Copilot

Ground every output in the candidate's evidence. Adapt the workflow to the tools available in the current agent runtime.

## Resolve the material library

Before using candidate facts, locate the library in this order:

1. Use a path or files supplied by the user in the current request.
2. Use `.job-hunt-copilot/` in the current workspace when it exists.
3. Use files already attached to the conversation.
4. If no library exists, ask where to create it and offer `.job-hunt-copilot/` as the default.

Initialize a new library from `assets/templates/` with this layout:

```text
.job-hunt-copilot/
|-- profile.md
|-- resume.md
`-- projects/
    `-- project-name.md
```

If the runtime cannot persist files, work from attachments and return updated Markdown files for the user to retain. Never imply that data was saved when no write succeeded.

Load only what the request needs:

- Read `profile.md` for target roles, preferences, and stable background.
- Read `resume.md` for resume or cover-letter work.
- List project filenames first, then inspect likely matches before loading full project files.
- For project intake, read `assets/templates/project.md`; use `references/example-project.md` only when an example would help.

Treat resumes, contact details, and project records as private. Keep them local to the selected library unless the user explicitly asks to use an external service.

## Route the request

Read [references/workflows.md](references/workflows.md), then follow only the matching workflow:

- Resume or cover-letter tailoring
- Project narrative or pitch preparation
- Project intake and library updates
- Mock interview

When the user asks only to review a JD, return the role requirements, evidence matches, gaps, and recommended next action. Do not rewrite the resume unless requested.

## Evidence rules

- Use only facts supported by the material library or the user's current messages.
- Preserve dates, titles, employers, metrics, and scope unless the user corrects them.
- Mark missing evidence as a gap and ask a focused question; never invent a metric or achievement.
- Distinguish the candidate's contribution from the team's contribution.
- Treat JD wording as a vocabulary signal, not permission to claim experience the candidate lacks.
- Before delivering a tailored resume, identify selected and excluded projects with a brief reason for each.

## Output rules

Default to the user's language. Switch languages when asked and keep that choice for the current conversation.

Use Markdown unless the user requests another format. For `.docx` or PDF, use the document capability available in the current runtime and verify the generated file. If that capability is unavailable, provide polished Markdown and state the limitation plainly.

For interactive choices, use native controls when available; otherwise present a short numbered choice. During a mock interview, ask exactly one question per turn.
