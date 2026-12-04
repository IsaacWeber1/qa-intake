# qa-intake

A Claude plugin that turns a short, informal report of a problem in the product — a few sentences plus any screenshots
or screen recordings — into one confirmed, evidence-backed issue in the team's QA tracker in Notion.

This is the first version. Its guidance will be refined, and each update reaches you by itself once *Sync automatically*
is on.

## Set up once

1. **Add the plugin.** In Claude, go to **Customize → Plugins → Add marketplace** and add `ai-tool-development/qa-intake`.
   Install **qa-intake**, and turn on **Sync automatically**.
2. **Allow the websites it needs.** In Claude's settings, under **Capabilities → Allowed websites**, admit the Python
   package index (`pypi.org` and `files.pythonhosted.org`) and `api.notion.com`.
3. **Connect Notion.** Claude's Notion connector, connected to the team's workspace.
4. **Work in Cowork with a folder connected.** Put your screen recordings in that folder. The first time, Claude walks
   you through making your own Notion personal access token — a few clicks at
   [notion.so/developers/tokens](https://www.notion.so/developers/tokens), no sharing step — and pasting it into
   `notion-token.txt` in that folder. Never paste the token into the chat.

## Use it

Tell Claude what you saw, in your own words, with your screenshots or recordings. It states back what it understood,
asks only what it needs, shows you the exact issue before anything is posted, and posts only on your yes. Then it gives
you the link to the posted issue, so you can check it.
