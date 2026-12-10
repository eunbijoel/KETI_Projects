# skills/ — 센터 자체 개발 스킬

센터에서 작성·유지하는 Agent Skill을 둡니다.

## 규칙

- 각 스킬은 `skills/<skill-name>/` 디렉터리
- 필수 파일: `SKILL.md` (YAML frontmatter + 지침)
- `name` frontmatter 값은 디렉터리명과 동일 (소문자·숫자·하이픈)
- 선택: `scripts/`, `references/`, `assets/`
- 신규 스킬은 `templates/skill-scaffold`를 복사해 시작합니다
- `catalog.yaml`에 등록하고 초기 `status`는 `unverified`

현재 센터 자체 스킬은 아직 없습니다. (초기 부트스트랩)
