# Example: link library skills into Claude Code

From the library root (`AI Agent Skill Library/`):

```bash
mkdir -p ~/.claude/skills

ln -sfn "$(pwd)/upstream/HWPX-CLAUDE-SKILL" \
  ~/.claude/skills/hwpx

ln -sfn "$(pwd)/upstream/architecture-diagram-skill/skills/architecture-diagram" \
  ~/.claude/skills/architecture-diagram

# After adding a center skill:
# ln -sfn "$(pwd)/skills/<skill-name>" ~/.claude/skills/<skill-name>
```

Then ask the agent using triggers from each `SKILL.md` (e.g. “한글 보고서 HWPX로 만들어줘”, “interactive architecture diagram for …”).
