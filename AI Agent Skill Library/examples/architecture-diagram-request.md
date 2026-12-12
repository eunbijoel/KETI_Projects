# Example prompt: architecture-diagram skill

Use after the skill is linked into your coding agent.

```text
Build an interactive architecture diagram (single HTML + companion markdown)
for a local coding-agent setup:

Nodes:
- Engineer (user)
- Coding Agent (IDE agent)
- Skill Library (this repo catalog + SKILL.md files)
- Optional Local LLM runtime

Flows:
1) Skill discovery — agent reads catalog.yaml / SKILL.md descriptions
2) Skill execution — agent follows SKILL.md; may call reviewed scripts
3) Verification — tests/ structure checks mark status verified/unverified

Modes:
- offline (local files only)
- online (may fetch public docs; still no secrets)

Do not invent internal KETI systems. Keep labels generic and public-safe.
Write architecture.html and architecture.md in the working directory.
```
