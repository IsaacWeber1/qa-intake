# Contributing to qa-intake

This repository is the qa-intake plugin's source: the skill
(`plugins/qa-intake/skills/qa-intake/SKILL.md`), the team's authoring standard it drafts to
(`plugins/qa-intake/skills/qa-intake/references/authoring-standard.md`), and its scripts
(`plugins/qa-intake/skills/qa-intake/scripts/`).

## Report a problem

Use the [Problem with the tool](https://github.com/ai-tool-development/qa-intake/issues/new?template=tool-problem.yml)
form, or tell Claude while you use the plugin: it drafts the report, or a fix, and submits it for you once you agree.
Issues are public: never include a Notion token, your team's tracker contents or anything else private.

## Propose a change

1. Fork the repository and make the change on a branch.
2. Raise the plugin's `version` in `plugins/qa-intake/.claude-plugin/plugin.json` (for example 1.0.0 to 1.0.1).
   Without a raised version, the change reaches no one.
3. Try it end to end: add your fork as a marketplace in Claude and install the plugin from it, or test it locally in
   an equivalent way, then run a real report through it.
4. Open a pull request saying what changed, why, and how you tried it.

Never commit a Notion token or anything from the tracker.

## How a change is reviewed

Every change reaches `main` through a pull request, merged once a maintainer has approved it. A change to the authoring
standard (`plugins/qa-intake/skills/qa-intake/references/authoring-standard.md`) also needs the approval of its code
owners, the maintainers team.

## What a merge does

A change merged to `main` with a raised `version` reaches everyone who has the plugin with *Sync automatically* on.

## License

Contributions are made under this repository's license, the [Apache License 2.0](LICENSE).
