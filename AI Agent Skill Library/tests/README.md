# tests/ — 스킬 검증

초기 단계에서는 **구조·카탈로그 정합성**만 검사합니다.  
upstream 스크립트 실행 테스트는 코드 리뷰 후에 추가합니다.

## 현재 테스트

```bash
cd "AI Agent Skill Library"
python3 tests/test_catalog_structure.py
```

검사 항목:

- `catalog.yaml` 파싱
- `status: unverified|verified|reference-only`만 허용
- submodule/센터 스킬의 `skill_md_path` 파일 존재
- `reference-only` 항목은 로컬 `skill_md_path`가 없어야 함
- 센터 스킬 디렉터리의 `SKILL.md` frontmatter `name` ≈ 디렉터리명

## 향후

- 스킬별 스모크 테스트 (`tests/skills/<id>/`)
- CI에서 submodule checkout + 구조 검사
- 검증 통과 시 `catalog.yaml`의 `status`를 `verified`로 승격
