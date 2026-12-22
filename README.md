# 🧩 All-in-One Skill — 2,868 Skills Direct

![Skills](https://img.shields.io/badge/skills-2868-blue) ![Author](https://img.shields.io/badge/collected_by-Its2Pawan-black) ![License](https://img.shields.io/badge/license-MIT-green)

**Collected by [Its2Pawan](https://github.com/Its2Pawan)** — every skill is **direct in this repo** under [`skills/`](skills/) (`skills/<name>/SKILL.md`), downloadable by any agent. No index-only trick.

## 🚀 Install with npx (any agent)
```bash
# Claude Code  -> ~/.claude/skills
npx -y github:Its2Pawan/all-in-one-skill install claude
# Codex        -> ~/.codex/skills
npx -y github:Its2Pawan/all-in-one-skill install codex
# Cursor       -> ~/.cursor/skills
npx -y github:Its2Pawan/all-in-one-skill install cursor
# Gemini CLI   -> ~/.gemini/skills
npx -y github:Its2Pawan/all-in-one-skill install gemini
# Copilot      -> ./.github/skills (project)
npx -y github:Its2Pawan/all-in-one-skill install copilot --project
# Windsurf     -> ~/.windsurf/skills
npx -y github:Its2Pawan/all-in-one-skill install windsurf
# Muse         -> ~/workspace/custom-skills
npx -y github:Its2Pawan/all-in-one-skill install muse
# Generic agents dir -> ~/.agents/skills
npx -y github:Its2Pawan/all-in-one-skill install agents
# ALL agents at once
npx -y github:Its2Pawan/all-in-one-skill install all
# Only specific skills
npx -y github:Its2Pawan/all-in-one-skill install claude webdev,yt-viral,game-design-core
```

## 🔍 List / search
```bash
npx -y github:Its2Pawan/all-in-one-skill list
npx -y github:Its2Pawan/all-in-one-skill search youtube
```

## 📥 Direct download
```bash
git clone https://github.com/Its2Pawan/all-in-one-skill.git
cp -r all-in-one-skill/skills/* ~/.claude/skills/   # or your agent's skills dir
```
Single skill: open `skills/<name>/SKILL.md` on GitHub and copy it, or:
```bash
curl -L https://raw.githubusercontent.com/Its2Pawan/all-in-one-skill/main/skills/webdev/SKILL.md
```

## 🧭 Router
Root [`SKILL.md`](SKILL.md) is the master router — installed automatically as `all-in-one` skill. Catalog: [`catalog/skills-index.json`](catalog/skills-index.json), categories: [`docs/CATEGORIES.md`](docs/CATEGORIES.md).

> Note: repo ships each skill's `SKILL.md` (the instruction file agents load). Some upstream skills also have helper scripts/assets in their original repos; those keep their own licenses. Review any skill before running scripts it mentions.

## License
MIT — Collected by Its2Pawan for this collection/installer. Individual skills keep their original licenses.
