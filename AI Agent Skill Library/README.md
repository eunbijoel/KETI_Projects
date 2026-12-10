# AI Agent Skill Library

KETI 센터 공통 **Agent Skill** 라이브러리입니다.  
코딩 에이전트(Claude Code, Cursor, Gemini CLI 등)가 동일한 스킬 규약으로 문서·다이어그램·업무 절차를 재사용할 수 있도록 구성합니다.

현재 단계는 **초기 라이브러리 구축**만 포함합니다. 별도 UI·웹서비스는 제공하지 않습니다.

Agent Skills 표준: [agentskills.io/specification](https://agentskills.io/specification)

---

## 목적

- 외부 공개 스킬을 **출처·라이선스 유지**한 채 연동 (Git Submodule)
- 센터 자체 스킬을 **표준 `SKILL.md` 구조**로 축적
- 로컬 코딩 에이전트 연동 및 **지속 검증(tests/)** 기반 마련
- 내부 문서·인증정보·기밀자료는 이 라이브러리에 포함하지 않음

---

## 디렉터리 구조

```text
AI Agent Skill Library/
├── upstream/          # 외부 공개 스킬 (Git Submodule)
├── skills/            # 센터 자체 개발 스킬
├── templates/         # 센터 표준 스킬/문서 양식
├── examples/          # 설치·호출 예제 (실행 가능한 샘플 입력)
├── tests/             # 스킬 검증 하네스·체크리스트
├── catalog.yaml       # 스킬 카탈로그 (메타데이터·검증 상태)
└── README.md
```

| 경로 | 역할 |
| --- | --- |
| `upstream/` | 외부 원본 저장소. 라이선스·출처를 그대로 유지 |
| `skills/` | 센터에서 작성·유지하는 스킬 (`skills/<name>/SKILL.md`) |
| `templates/` | 신규 스킬 스캐폴드, 센터 표준 양식 |
| `examples/` | 에이전트 연동·호출 예시 (민감정보 없음) |
| `tests/` | 구조 검증·스모크 테스트 골격 |
| `catalog.yaml` | 스킬명, 기능, URL, 라이선스, 버전, 검증 상태, `SKILL.md` 경로 |

---

## 설치 방법

### 1) 저장소 클론 (서브모듈 포함)

```bash
git clone --recurse-submodules https://github.com/eunbijoel/KETI_Projects.git
cd "KETI_Projects/AI Agent Skill Library"
```

이미 클론한 경우:

```bash
cd KETI_Projects
git submodule update --init --recursive
```

### 2) 코딩 에이전트에 스킬 연결 (예시)

에이전트마다 스킬 탐색 경로가 다릅니다. 심볼릭 링크 또는 복사로 연결합니다.

**Claude Code (개인 스킬 디렉터리 예시)**

```bash
# HWPX (저장소 루트에 SKILL.md)
ln -s "$(pwd)/upstream/HWPX-CLAUDE-SKILL" ~/.claude/skills/hwpx

# Architecture Diagram (스킬은 하위 폴더에 위치)
ln -s "$(pwd)/upstream/architecture-diagram-skill/skills/architecture-diagram" \
  ~/.claude/skills/architecture-diagram
```

**프로젝트 단위 (Claude Code)**

```bash
mkdir -p .claude/skills
ln -s "../../AI Agent Skill Library/upstream/HWPX-CLAUDE-SKILL" .claude/skills/hwpx
ln -s "../../AI Agent Skill Library/upstream/architecture-diagram-skill/skills/architecture-diagram" \
  .claude/skills/architecture-diagram
```

센터 자체 스킬은 `skills/<skill-name>`을 동일하게 연결합니다.

---

## 스킬 사용 방법

1. `catalog.yaml`에서 스킬의 `skill_md_path`, `status`, `dependencies`, `how_to_run`을 확인합니다.
2. `status: unverified`인 스킬은 **검증 전**입니다. 외부 스크립트는 검토 후 실행하세요.
3. 에이전트에게 스킬 트리거 키워드로 요청하거나, 해당 `SKILL.md`를 컨텍스트로 제공합니다.

### 현재 연동된 외부 스킬 (요약)

| 스킬 | SKILL.md | 실행 개요 | 의존성 (문서 기준) |
| --- | --- | --- | --- |
| HWPX Document Generator | `upstream/HWPX-CLAUDE-SKILL/SKILL.md` | `python scripts/generate_hwpx.py --output … --config …` | Python 3.9+, 표준 라이브러리만 (외부 pip 패키지 없음) |
| Architecture Diagram | `upstream/architecture-diagram-skill/skills/architecture-diagram/SKILL.md` | `assets/template.html` 기반 HTML/MD 생성; 선택적으로 `node references/spec.js …` | Node.js(도구 스크립트용). npm 설치 불필요. MCP는 Node ≥ 18 |
| Anthropic PPTX | 재배포하지 않음 | 공식 저장소/API 참조 | 카탈로그에 **참조 링크만** 등록 |

상세 출처·라이선스·검증 상태는 `catalog.yaml`을 보세요.

---

## 신규 스킬 추가 방법

### A. 센터 자체 스킬 (`skills/`)

1. 스캐폴드 복사:

```bash
cp -r templates/skill-scaffold "skills/my-skill-name"
```

2. `skills/my-skill-name/SKILL.md` frontmatter의 `name`을 **디렉터리명과 동일**하게 맞춥니다.  
   (`name`: 소문자·숫자·하이픈, 최대 64자 — [Agent Skills 명세](https://agentskills.io/specification))
3. `description`에 **무엇을 / 언제** 쓰는지 명확히 적습니다.
4. 필요 시 `scripts/`, `references/`, `assets/`에 보조 자료를 둡니다.
5. `catalog.yaml`에 항목을 추가하고 `status: unverified`로 시작합니다.
6. `tests/`에 구조 검사 또는 스모크 케이스를 추가한 뒤, 통과하면 `verified`로 올립니다.

### B. 외부 스킬 (`upstream/`)

```bash
cd "/path/to/KETI_Projects"
git submodule add https://github.com/<org>/<repo>.git \
  "AI Agent Skill Library/upstream/<repo-name>"
```

- 원본 `LICENSE`·출처를 유지합니다 (복제·수정본을 임의로 재라이선스하지 않음).
- `catalog.yaml`에 원본 URL, 라이선스, `skill_md_path`, `status: unverified`를 등록합니다.
- **재배포가 제한되거나 정책상 포함하지 않는 스킬**은 submodule로 넣지 말고 카탈로그에 참조만 남깁니다.

---

## 검증·안전 규칙

- 검증하지 않은 스킬은 `catalog.yaml`에서 `status: unverified`로 유지합니다.
- 외부 스크립트는 **코드 리뷰 전 실행하지 않습니다.**
- 내부 문서, API 키, 인증정보, 기밀 샘플은 커밋하지 않습니다.
- 로컬 코딩 에이전트 연동 시에도 공개 가능한 예제만 `examples/`에 둡니다.

구조 스모크 테스트:

```bash
cd "AI Agent Skill Library"
python3 tests/test_catalog_structure.py
```

---

## 관련 문서

- `catalog.yaml` — 스킬 인벤토리
- `upstream/README.md` — 외부 스킬·서브모듈 정책
- `templates/skill-scaffold/SKILL.md` — 센터 표준 스킬 양식
- `examples/README.md` — 사용 예제 안내
- `tests/README.md` — 검증 절차

---

<sub>AI Agent Skill Library · bootstrap 2026-12</sub>
