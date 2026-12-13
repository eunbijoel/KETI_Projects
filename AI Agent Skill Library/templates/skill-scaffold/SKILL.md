---
name: skill-scaffold
description: >
  Template for a new KETI center Agent Skill. Replace this description with
  what the skill does and when the agent should use it.
license: TBD
metadata:
  owner: KETI
  status: scaffold
---

# Skill title

## When to use

- Trigger phrases / file types / workflows that should activate this skill

## Steps

1. Collect required inputs
2. Apply center conventions (link to `references/` if needed)
3. Produce outputs and validate

## Examples

```text
User: …
Expected: …
```

## Safety

- Do not embed credentials, internal-only documents, or confidential samples
- Prefer scripts under `scripts/` for deterministic steps; document dependencies

## References

- See `references/` for longer specs
- See `assets/` for copyable templates
