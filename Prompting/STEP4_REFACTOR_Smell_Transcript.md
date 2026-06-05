# UnitConverter STEP 4d — REFACTOR Smell Scan Transcript

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_06 |
| **단계** | STEP 4d — Refactor Smell Scan (`/refactor-smell`) |
| **일자** | 2026-06-05 |
| **형식** | Cursor Agent 대화 기록 export |
| **위치** | `Prompting/` |
| **연계 Report** | [`Report/06.UnitConverter_REFACTOR_Smell_Report.md`](../Report/06.UnitConverter_REFACTOR_Smell_Report.md) (v0.1) |
| **선행 Report** | [`Report/05.UnitConverter_GREEN_D_SOL_01_Report.md`](../Report/05.UnitConverter_GREEN_D_SOL_01_Report.md) (v0.1) |
| **선행 Transcript** | [`STEP4_GREEN_D_SOL_01_Golden_Transcript.md`](./STEP4_GREEN_D_SOL_01_Golden_Transcript.md) |

---

## 세션 설정

**목표**
- `/refactor-smell` — `src/` · `tests/` 스멜 스캔 (코드 수정·commit 금지)
- Phase: Refactor \| Track: Logic+UI
- Change Budget 내 `/refactor-safe` 후보 1~3건 산출
- 브랜치: `refactoring`

**전제**
- Report 05 D-SOL-01 GREEN + Golden Master 완료 (19 passed)
- Report 04 §10-3·Report 05 §9: REFACTOR — row-major·포맷 중복 정리 예정

**근거**
- `Report/04`, `Report/05`, `src/entity/`, `src/boundary/`, `src/control/`, `tests/`

---

## 대화 기록

### [User] `/refactor-smell`

```
/refactor-smell
Phase: refactor | Scope: src/ tests/ | Track: Logic+UI
전제 확인:
python -m pytest tests/ -v
→ 전부 PASS 아니면 중단하고 알려줘.
다음 스멜 표로 src/·tests/ 스캔 (코드 수정·commit 금지):
| 우선순위 | 스멜 | 위치(파일:함수) | 근거 | Change Budget 내 리팩터 후보 |
| P0/P1/P2 | Long Method (>25줄·책임2+) | | | |
| | Duplicated Code (10선 합 반복) | | | |
| | Mysterious Name | | | |
| | Magic Number (34/16/4 constants 밖) | | | |
| | ECB 위반 (import·entity E001~E005) | | | |
| | Feature Envy (boundary 도메인 로직) | | | |
Change Budget: 파일≤3 · 클래스≤1 · 메서드≤3
출력: P0/P1/P2 표 + /refactor-safe 에 넘길 후보 1~3개 (Budget 내)
다음: 가장 P0 1개만 골라 /refactor-safe 실행하라고 안내.
```

---

### [Agent] 전제 pytest + 스멜 스캔

**수행**
- 브랜치 확인: `refactoring`
- `python -m pytest tests/ -v` 실행
- `src/` 14파일 · `tests/` 7파일 전역 Read·Grep
- import 방향(ECB), E001~E005, row-major·포맷 중복, 매직넘버 점검

**pytest (전제):**

```
19 passed in 0.06s
```

**판단 — P0**

| 스멜 | 위치 | 근거 |
|------|------|------|
| Duplicated Code | `converter.py:to_all_units` · `sol.py:solve_step_a` | row-major 2줄 정렬 패턴 동일 |
| Duplicated Code | `sol.py` · `output_formatter.py` | FR-OUT-01 `_format_number` + 줄 템플릿 이중 구현 |

**판단 — P1**

| 스멜 | 위치 | 근거 |
|------|------|------|
| Magic Number | `output_formatter.py` | `decimal_places=1` vs `DECIMAL_PLACES` SSOT |
| Duplicated Code | `convert_length.py` · `converter.py` | unknown unit 이중 검증 |
| Duplicated Code | `conftest.py` · `constants.py` | `g1_row_major_axes` 튜플 중복 |

**판단 — P2 / 해당 없음**

- Mysterious Name: `sol.py`, `solve_step_a` (워크숍 ID)
- test_cli 반복 패턴, `_approval.assert_matches_golden` ~34줄 (단일 책임)
- ECB·E001~E005·Feature Envy·34/16/4·Long Method(`src/`) — 해당 없음

**`/refactor-safe` 후보 3건**

| # | 후보 | Budget |
|:--:|--|:--:|
| 1 | `order_row_major_keys()` SSOT — `constants.py` + `converter.py` + `sol.py` | 3파일 · 1함수 |
| 2 | FR-OUT-01 포맷 SSOT — entity 헬퍼 + `OutputFormatter` 위임 | 2~3파일 · 2~3메서드 |
| 3 | `DECIMAL_PLACES` + control 중복 검증 제거 | 2파일 · 1메서드 |

**완료 보고 (채팅)**
- 전제: **19 passed**
- 코드 변경: **없음**
- 권장 다음: P0 **후보 #1** → `/refactor-safe`

---

### [User] Report·Transcript Export

```
Report 폴더에 보고서 생성하고 export transcript 진행해줘
```

---

### [Agent] 문서 Export

| 파일 | 내용 |
|------|------|
| `Report/06.UnitConverter_REFACTOR_Smell_Report.md` | Smell Scan P0/P1/P2·후보 3건·다음 단계 |
| `Prompting/STEP4_REFACTOR_Smell_Transcript.md` | 본 Transcript |

**검증:** 스캔 세션 — 코드 미변경, pytest 19 passed (전제 유지)

---

## 세션 결과 요약

### 완료

- [x] 전제 pytest 19 passed
- [x] `src/`·`tests/` 6종 스멜 카테고리 스캔
- [x] P0 2 · P1 3 · P2 3 · 해당 없음 4 분류
- [x] Change Budget 내 `/refactor-safe` 후보 3건
- [x] P0 후보 #1 `order_row_major_keys()` 권장 안내
- [x] Report 06 + Transcript Export

### 미완 (의도적)

- [ ] `/refactor-safe` 실행 (후보 #1)
- [ ] 후보 #2 FR-OUT-01 포맷 SSOT
- [ ] 후보 #3 DECIMAL_PLACES + control 중복 검증
- [ ] git commit (사용자 요청 대기)

### pytest

| 명령 | 결과 |
|------|------|
| `python -m pytest tests/ -v` (전제) | 19 passed |

### Agent 도구 (요약)

- Shell: pytest 전제, `git branch --show-current` → `refactoring`
- Read: `src/entity/*`, `src/boundary/*`, `src/control/*`, `tests/*`, Report 04·05
- Grep: import 방향, E001~E005, row-major·format 중복, 34/16/4
- Write: Report/06, 본 Transcript

---

## Transcript 메타

- **총 User 턴:** 2 (`/refactor-smell` → Export)
- **코드 변경:** 없음 (스캔 전용)
- **브랜치:** `refactoring`
- **보내기 일시:** 2026-06-05
- **이전 Transcript:** [`STEP4_GREEN_D_SOL_01_Golden_Transcript.md`](./STEP4_GREEN_D_SOL_01_Golden_Transcript.md)
