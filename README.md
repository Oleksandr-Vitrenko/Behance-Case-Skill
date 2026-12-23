# Product Case Director

A portable art direction skill for ChatGPT and Claude. Turn real interfaces into visual-first Behance projects, covers and launch shots. Preserve the product’s character across restrained, playful, tactile and experimental work.

**[Download the skill ZIP](./product-case-director.zip)** · [Single-file prompt](./Product-Case-Director.md) · [Browse 78 reference studies](./product-case-director/references/atlas.md) · [Download the interactive index](./Reference-Atlas.html)

## Primary Behance references · BN Digital

1. [OOMI — AI-Powered Content Studio](https://www.behance.net/gallery/241254517/OOMI-AI-Powered-Content-Studio)
2. [AQEA — Jewelry defined digitally](https://www.behance.net/gallery/231399331/AQEA-Jewelry-defined-digitally)
3. [Vorxs — All-in-one financial management tool](https://www.behance.net/gallery/210519059/Vorxs-All-in-one-financial-management-tool)

Use the three cases as a quality benchmark. Read the [15 study exercises](./product-case-director/references/benchmarks.md) to translate pacing, material, scale and information design into a new composition. The separate Awwwards atlas contains short composition notes from previews across 13 categories. Each reference links to its source. Open the full work for sequence analysis.

## Setup

Download **product-case-director.zip** from the file page. GitHub’s repository ZIP contains extra files and is intended for source access.

- **ChatGPT** — when available, open [Skills](https://chatgpt.com/skills), select Add → Upload from your computer and choose the skill ZIP. [OpenAI guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** — open Customize → Skills, add a skill and upload the same ZIP. Enable it. [Anthropic guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- **Without installation** — attach Product-Case-Director.md alongside the approved assets. Ask the assistant to follow the attached guide. All reference notes are included.
- **Claude Code** — copy the product-case-director folder into .claude/skills/ in the target project.

The skill provides instructions and optional local scripts. Figma access, web browsing, rendering tools, fonts, licensed assets and Blender depend on the host. A chat without file rendering cannot guarantee a finished visual export. The index is a standalone HTML file. Open it locally. Preview images load from Awwwards only if enabled.

## Try it

> Use Product Case Director. Study the attached desktop screens. Create a visual-first Behance case in English with an original signature device based on the primary interaction. Keep the UI intact. Deliver numbered images, a cover and a preview. No publishing.

> Зроби кейс із цих екранів дитячого застосунку. Збережи персонажів і кольори, використай силуети з уроків для переходів. Покажи, як дитина вибирає історію та починає читати. Без 3D і вигаданих результатів.

> Build a monochrome B2B case from the approved screens. Preserve alert colors and data. Compare a flat editorial route with a spatial one, choose the stronger concept and export the final visuals.

## Local tools

Run from the product-case-director folder with Python 3.10+ and no extra packages.

```sh
python3 scripts/select.py --tags
python3 scripts/select.py dark data finance --limit 5
python3 scripts/select.py playful illustration mobile --limit 5
python3 scripts/check_pack.py /path/to/numbered-png-folder --scale 2
```

Search prioritizes tag matches and uses technique text for adjacent ideas. The PNG checker reads names and dimensions only. Visually inspect the final pack separately.

## Scope

All examples are instructional. The skill includes no client screens, login data, third-party design assets or paid mockups. Linked work belongs to its respective creators. No affiliation with the referenced studios or platforms is implied.
