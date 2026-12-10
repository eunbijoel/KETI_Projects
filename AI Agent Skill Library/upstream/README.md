# upstream/ — 외부 공개 스킬

이 디렉터리는 **제3자 공개 Agent Skill**을 Git Submodule로 연동합니다.

## 정책

- 원본 저장소의 `LICENSE`, README, 출처 표기를 유지합니다.
- 서브모듈 내용을 센터 라이선스로 덮어쓰지 않습니다.
- 외부 스크립트는 **코드 검토 전 실행하지 않습니다.**
- 재배포가 제한되거나 정책상 벤더링하지 않는 스킬은 여기에 넣지 말고 `../catalog.yaml`에 참조만 등록합니다.

## 현재 서브모듈

| 디렉터리 | 원본 | 라이선스 | SKILL.md |
| --- | --- | --- | --- |
| `HWPX-CLAUDE-SKILL/` | https://github.com/Steven-A3/HWPX-CLAUDE-SKILL | GPL-3.0 | `./HWPX-CLAUDE-SKILL/SKILL.md` |
| `architecture-diagram-skill/` | https://github.com/konraddzbik/architecture-diagram-skill | MIT | `./architecture-diagram-skill/skills/architecture-diagram/SKILL.md` |

## 서브모듈 갱신

```bash
cd "/path/to/KETI_Projects"
git submodule update --remote -- "AI Agent Skill Library/upstream/<name>"
# catalog.yaml의 origin_commit / version 도 함께 갱신
```

## Anthropic PPTX

공식 PPTX 스킬은 이 폴더에 포함하지 않습니다.  
참조: https://github.com/anthropics/skills/tree/main/skills/pptx
