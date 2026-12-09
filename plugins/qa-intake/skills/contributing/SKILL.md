---
name: contributing
description: Helps someone who meets a problem with the qa-intake tool itself — a script that fails, a step in its guidance that is wrong, a setup that does not work as described — by drafting a report for the tool's maintainers, or a fix as a pull request, and submitting it for them once they agree. Use when the QA tool or its setup misbehaves, or when someone wants to report a problem with the QA tool or improve it.
---

# Reporting a problem with qa-intake, or proposing a fix

By default the person you are helping writes and files nothing: you draft it, show it, and on their yes submit it for
them.

1. Draft the report: what happened, at which step, the exact error text, what was expected, and where it ran (the
   Claude app; chat or Cowork). Where the fix is clear — a wrong line in this plugin's guidance, a script error whose
   cause the evidence shows — draft the fix as a pull request, the report as its description, saying how the change was
   checked and what was not. Leave out the Notion token, the tracker's contents and anything else private: everything
   on the repository is public.
2. Show them the exact report or pull request, and ask whether to submit it.
3. Submitting needs their own GitHub account. If they have none, walk them through making a free one: they open
   https://github.com/signup, or select **Continue with Google** there, follow its prompts, and verify their email
   address when asked.
4. On their yes, submit it for them with their own GitHub account, the standard open-source way: the report as an issue
   on `ai-tool-development/qa-intake`; a fix as a pull request from their fork of it, the plugin's `version` raised as
   the repository's CONTRIBUTING.md asks, which needs no access to the repository itself. Sign them in to GitHub where
   it asks, walking them through it, and give them the link to what you submitted. Only where GitHub cannot be reached
   from here, give them the link to the tool's issue form instead, filled with the report — a pull request's change
   described in it — each value URL-encoded; they open it signed in to GitHub and submit it:
   `https://github.com/ai-tool-development/qa-intake/issues/new?template=tool-problem.yml&title=<title>&what-happened=<…>&step=<…>&error=<…>&expected=<…>&environment=<…>`.
   Where that link would be long, fill only `title` and `what-happened`, and give the rest in chat to paste.
5. If they want to make a change themselves, point them to
   `https://github.com/ai-tool-development/qa-intake/blob/main/CONTRIBUTING.md`.
