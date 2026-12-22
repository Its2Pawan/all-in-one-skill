# 🧩 All-in-One Skill — 2,867 Skills, One Router

![Skills](https://img.shields.io/badge/skills-2867-blue) ![Author](https://img.shields.io/badge/author-Its2Pawan-black) ![License](https://img.shields.io/badge/license-MIT-green) ![Categories](https://img.shields.io/badge/categories-20-purple)

**By [Its2Pawan](https://github.com/Its2Pawan)** — a master skill that routes any task to the right skill from a library of **2,867 installed skills**, organized into 20 categories.

> This repo is an **index + router**, not a copy of every skill. Skill contents stay in their original folders/repos (size + licenses); this repo tells your agent which skill to open and when.

## ✨ Categories
Webdev · YouTube/Video · Game-dev · Discord · Minecraft · Automation (830 Rube MCP skills) · Voice/Audio · Design · Android/Mobile · Security · AI Agents · Backend · Database · DevOps/Hosting · Marketing/Social · Writing/Content · Business/Finance · Testing/QA · Git/GitHub · General

## 🚀 Setup
```bash
git clone https://github.com/Its2Pawan/all-in-one-skill.git
cp -r all-in-one-skill ~/workspace/custom-skills/all-in-one
```
Your agent discovers `all-in-one` and uses it first for every task.

## 🔍 Search the catalog
```bash
python3 scripts/search-skills.py youtube --limit 10
python3 scripts/search-skills.py discord --category discord
python3 scripts/search-skills.py game --category game-dev
```
Full machine-readable index: [`catalog/skills-index.json`](catalog/skills-index.json) — name, category, path, description for all 2,867 skills.

## 🧭 How routing works
1. Task comes in → match work type to a category in `SKILL.md`.
2. Search the index for the most specific skill.
3. Read that skill's `SKILL.md` and follow it.
4. Report which skill was used.

## 🔄 Regenerate index
After installing new skills into `~/workspace/custom-skills`:
```bash
python3 scripts/generate-index.py
```

## 📦 What's inside
| File | Purpose |
|---|---|
| `SKILL.md` | Master router skill (agent entry point) |
| `catalog/skills-index.json` | 2,867-skill index with categories |
| `scripts/search-skills.py` | CLI search over the index |
| `scripts/generate-index.py` | Rebuild index from installed skills |
| `docs/CATEGORIES.md` | Category guide |

## License
MIT © Its2Pawan. Indexed third-party skills keep their own licenses.
