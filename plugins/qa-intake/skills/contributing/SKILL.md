---
name: contributing
description: Helps someone who meets a problem with the qa-intake tool itself — a script that fails, a step in its guidance that is wrong, a setup that does not work as described — by drafting a report for the tool's maintainers, or a fix as a pull request, and, once they agree, doing every submission step it can and giving them a filled-in link to submit. Use when the QA tool or its setup misbehaves, or when someone wants to report a problem with the QA tool or improve it.
---

# Reporting a problem with qa-intake, or proposing a fix

By default the person you are helping writes and files nothing: you draft it, show it, and on their yes do every step
you can, leaving them one click on GitHub for each submission.

1. Draft the report: what happened, at which step, the exact error text, what was expected, and where it ran (the
   Claude app; chat or Cowork). Where the fix is clear — a wrong line in this plugin's guidance, a script error whose
   cause the evidence shows — draft the fix as a pull request, the report as its description, saying how the change was
   checked and what was not. Leave out the Notion token, the tracker's contents and anything else private: everything
   on the repository is public.
2. Show them the exact report or pull request, and ask whether to submit it.
3. Submitting needs their own GitHub account. If they have none, walk them through making a free one: they open
   https://github.com/signup, or select **Continue with Google** there, follow its prompts, and verify their email
   address when asked.
4. On their yes, submit it the standard GitHub way, under their own account. How depends on where you run:
   - **Claude Code on their own computer** (`CLAUDE_CODE_REMOTE` isn't `true`) with `gh auth status` showing them
     signed in: use GitHub's CLI as usual. A report: `gh issue create --repo ai-tool-development/qa-intake`, the
     form's sections in the body. A fix: `gh repo fork ai-tool-development/qa-intake --clone`, branch from `main`, make
     the change, raise `version` in `plugins/qa-intake/.claude-plugin/plugin.json`, commit, push, then
     `gh pr create --repo ai-tool-development/qa-intake`. Give them the link it prints.
   - **An Anthropic-hosted session** — a chat, Cowork or Claude Code on the web (`CLAUDE_CODE_REMOTE` is `true`): its
     GitHub access goes through Anthropic's proxy, which serves only repositories attached to the session and refuses
     `gh pr` and `gh issue`. It can push to their fork but can't open an issue or pull request here for someone who
     isn't a maintainer, so do every step you can and give them one click for the rest, as below.
   - **Neither** (no signed-in `gh`, and no `add_repo`): give them the issue link in 2, a fix described in it.

   In a hosted session:
   1. Find their GitHub login: `gh api user --jq .login`. If that fails, the session has no GitHub account: give them
      the issue link in 2, a fix described in it, and stop there.
   2. A report: give them the issue form's link, filled with the report, each value URL-encoded:
      `https://github.com/ai-tool-development/qa-intake/issues/new?template=tool-problem.yml&title=<title>&what-happened=<…>&step=<…>&error=<…>&expected=<…>&environment=<…>`.
      They open it signed in to GitHub, tick the box and submit it. Where the link would be long, fill only `title` and
      `what-happened`, and give the rest in chat to paste.
   3. A fix, as a pull request:
      1. A maintainer: try `add_repo` with push access on `ai-tool-development/qa-intake`. If it attaches, branch,
         commit and push there, and give them the link in 4 with `main...<branch>`. Otherwise, their fork:
      2. Try `add_repo` with push access on `<login>/qa-intake`. If it isn't found, give them
         https://github.com/ai-tool-development/qa-intake/fork, where they select **Create fork**; then try again. It
         attaches straight away.
      3. Clone it, fetch this repository's `main`, branch from it, make the change, raise `version` in
         `plugins/qa-intake/.claude-plugin/plugin.json`, commit, and push the branch to their fork.
      4. Give them the pull request's link, filled, each value URL-encoded:
         `https://github.com/ai-tool-development/qa-intake/compare/main...<login>:qa-intake:<branch>?quick_pull=1&title=<title>&body=<description>`.
         They check the change and select **Create pull request**. Where the link would be long, fill only `title`, and
         give the description in chat to paste.
      5. Review feedback: the session can't read the pull request's comments, so ask them to paste the reviewer's
         comments, or read them with a GitHub connector if one is connected. Make the change and push it to the same
         branch, which updates the pull request; they select **Re-request review**.

   Never ask for access to this repository for someone who isn't a maintainer. In a hosted session never use `gh pr` or
   `gh issue`: the proxy refuses GitHub's GraphQL API, which they use.
5. If they want to make a change themselves, point them to
   `https://github.com/ai-tool-development/qa-intake/blob/main/CONTRIBUTING.md`.
