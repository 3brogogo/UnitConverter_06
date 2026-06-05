# UnitConverter STEP 4 — RED D-LOC-01 Transcript

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_06 |
| **단계** | STEP 4 — RED Test Plan (D-LOC-01) |
| **일자** | 2026-06-05 |
| **형식** | Cursor Agent 대화 기록 export |
| **Agent 세션 ID** | `b80ae390-3676-4c70-840a-a6d8172a44e0` |
| **위치** | `Prompting/` — Transcript 파일은 이 폴더에 저장 |
| **연계 Report** | [`Report/03.UnitConverter_RED_D_LOC_01_Report.md`](../Report/03.UnitConverter_RED_D_LOC_01_Report.md) |

---

## 세션 설정

**목표**
- `/red-test-plan` — entity · Logic · RED 묶음 D-LOC-01 (FR-LOC-01)
- C2C Rule 1~3, Track B 설계표, 테스트 플랜, ECB·Mock 점검
- `tests/`·`src/` **미생성** (플랜만)

**전제 (Phase 1 완료)**
- ECB Harness + 17 pytest GREEN ([`Report/02`](../Report/02.UnitConverter_Implementation_Progress_Report.md))
- entity: `length_unit`, `unit_registry`, `converter`
- 기존 Track B: `tests/entity/test_converter.py` (10 cases)

**근거 문서**
- `docs/PRD.md`, `.cursorrules`
- `Report/02`, entity 소스·기존 TC

---

## 대화 기록

### [User] `/red-test-plan` — D-LOC-01

```
/red-test-plan
Phase: red | Layer: entity | Track: Logic
이번 RED 묶음: D-LOC-01 (FR-LOC-01)
다음을 표로 작성해줘. tests/·src/ 파일은 만들지 마.
1. C2C 추적 (Rule 1~3 적용)
2. Track B (D-*) RED 설계표
3. 테스트 플랜 (test_d_loc_01.py, conftest G1, pytest 명령, ID 1~3)
4. ECB·Mock 점검
금지: src/ 수정, GREEN/REFACTOR, skip/xfail
완료 후: /red-skeleton 으로 넘길 준비 알림
```

---

### [Agent] PRD·코드베이스 조사

**수행**
- `docs/PRD.md`, `Report/02`, `.cursorrules` 읽기
- `FR-LOC-01`, `D-LOC-01`, `LOC` 전역 검색 → **PRD·repo 미정의**
- entity 구현 확인: `Converter.to_all_units`, `UnitRegistry`, `METER_TO_*` 상수
- `tests/entity/test_converter.py`, `conftest.py` 확인
- GitHub raw PRD 동일 확인 (FR-LOC 없음)

**판단**
- `FR-LOC-01` → **FR-CV-04/05, BR-03, NFR-04** C2C 귀속
- LOC = **meter 로컬 허브** + 결과 **row-major 좌표** (blank 슬롯 없음)
- `blank_coords_row_major` = 등록 단위 결과 맵의 키 순서·완전성 검증

---

### [Agent] RED 플랜 산출 (채팅)

**1. C2C**
- Rule 1: Test ID → PRD FR/BR/NFR 추적 (갭 명시)
- Rule 2: TD-D-LOC-01-01 — 키 순서 row-major **고정 assert 예**
- Rule 3: D-LOC-01-01~03 Given/When/Then

**2. Track B 설계표**
- 대상: `Converter.to_all_units` (+ 가능 `row_major_keys`)
- Invariant: meter 허브, blank 없음, feet↔yard 직접 상수 금지

**3. 테스트 플랜**
- 파일: `tests/entity/test_d_loc_01.py`
- 3 함수명, G1 conftest 픽스처 목록
- pytest: `::test_d_loc_01_blank_coords_row_major -v`

**4. ECB·Mock**
- Domain Mock 금지, E001~E005 emit 금지, skip/xfail 금지

**완료 메시지:** `/red-skeleton`으로 넘길 준비 완료

---

### [User] Report·Transcript Export

```
현재까지 작업내용 Report 폴더에 md파일을 만들고 Export transcript도 진행해줘
```

---

### [Agent] 산출물 생성

| 파일 | 내용 |
|------|------|
| `Report/03.UnitConverter_RED_D_LOC_01_Report.md` | RED D-LOC-01 플랜·C2C·다음 단계 |
| `Prompting/STEP4_RED_D_LOC_01_Transcript.md` | 본 Transcript |

**검증:** `python -m pytest -q` → **17 passed** (Phase 1 유지, RED TC 없음)

---

## 세션 결과 요약

### 완료

- [x] D-LOC-01 RED 테스트 플랜 (표 4종)
- [x] PRD 갭(`FR-LOC-01`) 및 C2C 귀속 문서화
- [x] `/red-skeleton` 선행 조건 정리
- [x] Report 03 + Transcript Export

### 미완 (의도적) — v0.1 시점

- [ ] `tests/entity/test_d_loc_01.py` 스켈레톤 → **v0.2에서 1/3 완료** ([`STEP4_RED_D_LOC_01_Skeleton_Transcript.md`](./STEP4_RED_D_LOC_01_Skeleton_Transcript.md))
- [ ] G1 conftest 픽스처 → **완료** (`tests/conftest.py`)
- [ ] RED fail 실행 → **D-LOC-01-02 1건 FAIL 확인**
- [ ] GREEN 구현

### Mom Test / SC 연결

| 항목 | 연결 |
|------|------|
| SC1 정확 변환 | D-LOC-01-01~03 수치 assert (hub·교차) |
| SC2 TC 검증 | 신규 3 RED → Phase 1 17과 분리 파일 |
| NFR-04 단일 출처 | G1 fixture가 `METER_TO_*` import만 |

### Agent 도구 사용 (요약)

- Read: PRD, Report/02, .cursorrules, entity/*, test_converter.py, conftest
- Grep/Glob: FR-LOC, D-LOC, red-test-plan (미발견)
- WebFetch: GitHub PRD raw (동일 내용 확인)
- Write: Report/03, 본 Transcript
- Shell: pytest 17 passed

---

## Transcript 메타

- **총 User 턴:** 2 (`/red-test-plan` → Export)
- **테스트:** 17 passed (RED TC 0)
- **코드 변경:** 없음 (플랜·문서만)
- **보내기 일시:** 2026-06-05
- **이전 Transcript:** [`STEP3_Implementation_Transcript.md`](./STEP3_Implementation_Transcript.md)
- **이전 Report:** [`Report/02.UnitConverter_Implementation_Progress_Report.md`](../Report/02.UnitConverter_Implementation_Progress_Report.md)
