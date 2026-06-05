# UnitConverter_06 — Product Requirements Document (PRD)

| 항목 | 내용 |
|------|------|
| **문서** | docs/PRD.md |
| **프로젝트** | UnitConverter_06 |
| **버전** | 0.1 (초안) |
| **일자** | 2026-06-05 |
| **상태** | Draft |
| **Problem Definition** | [`Report/01.UnitConverter_ProblemDefinition_Report.md`](../Report/01.UnitConverter_ProblemDefinition_Report.md) |

---

## 1. Overview

### 1.1 Product Summary

**UnitConverter**는 사용자가 입력한 길이(`단위:값`)를 기준으로 **meter, feet, yard** 간 변환 결과를 출력하는 Python CLI 프로그램이다.

Mom Test(STEP 1)에서 확인된 개발자 pain — **변환비율 반복 탐색·미검증** — 을 해소하기 위해, README 비율을 코드에 고정하고 **테스트로 정확성을 보장**하는 것을 1차 목표로 한다.

### 1.2 Background

| 출처 | 내용 |
|------|------|
| README | meter/feet/yard 변환, OCP/SRP, TC, 입력 검증 |
| Mom Test | 비율 미지·재검색(~3분)·결과 미검증("틀릴 수도") |
| Problem Definition | 진짜 problem = **비율 접근성 + 검증 부재** |

### 1.3 Product Vision (Phase 1)

개발자가 **비율을 다시 검색하지 않고**, **테스트 통과로** meter/feet/yard 변환 결과를 신뢰할 수 있는 CLI 변환기.

---

## 2. Goals & Non-Goals

### 2.1 Goals

| ID | Goal | Mom Test / SC 연결 |
|----|------|-------------------|
| G1 | `meter:값` → feet, yard **정확 변환** | SC1 |
| G2 | 변환·입력 검증 **TC 100% 통과** | SC2, E3 |
| G3 | OCP/SRP 준수 — 단위 추가 시 **최소 변경** | README 품질 |
| G4 | CLI 한 번 실행으로 **재검색 없이** 결과 확인 | SC3, E2 |

### 2.2 Non-Goals (Phase 1)

- 동적 단위 등록 (`1 cubit = 0.4572 meter`)
- JSON/YAML 설정 외부화
- JSON / CSV / 표 출력 포맷
- 웹 UI, API 서버
- meter/feet/yard 외 단위·물리량

---

## 3. Users & Personas

### Primary: Python 개발자 (실습자)

- **Needs:** README 요구사항 구현, 변환 정확성 확신
- **Pain:** 비율 몰라/기억 못해 검색, 결과 "틀릴 수도" 불안
- **Success:** TC green + CLI에서 `meter:2.5` 즉시 확인

---

## 4. User Stories

| ID | Story | Priority | Acceptance |
|----|-------|----------|------------|
| US1 | 개발자로서, `meter:2.5`를 입력하면 feet·yard 변환 결과를 **한 번에** 보고 싶다. | P0 | SC3 |
| US2 | 개발자로서, README 비율로 변환된 값이 **정확한지 TC로** 확인하고 싶다. | P0 | SC1, SC2 |
| US3 | 개발자로서, 잘못된 입력(형식·음수·미지 단위)에 **명확한 오류**를 받고 싶다. | P0 | SC2 |
| US4 | 개발자로서, 새 단위 추가 시 **기존 코드 변경을 최소화**하고 싶다. | P1 | OCP |
| US5 | 개발자로서, 클래스별 **역할이 분리**된 구조로 유지보수하고 싶다. | P1 | SRP |

---

## 5. Functional Requirements

### 5.1 Input

| ID | Requirement |
|----|-------------|
| FR-IN-01 | CLI 프롬프트로 `단위:값` 형식 입력 수신 (예: `meter:2.5`) |
| FR-IN-02 | `:` 구분자 없으면 오류 메시지 출력 후 종료 |
| FR-IN-03 | 값이 숫자가 아니면 오류 메시지 출력 |
| FR-IN-04 | **음수** 값이면 오류 처리 |
| FR-IN-05 | 지원하지 않는 단위면 오류 메시지 출력 |

### 5.2 Conversion

| ID | Requirement |
|----|-------------|
| FR-CV-01 | 지원 단위: **meter**, **feet**, **yard** |
| FR-CV-02 | `1 meter = 3.28084 feet` |
| FR-CV-03 | `1 meter = 1.09361 yard` |
| FR-CV-04 | feet ↔ yard는 **meter 기준**으로 환산 |
| FR-CV-05 | 입력 단위 → meter 기준값 → **모든 지원 단위**로 변환 출력 |

### 5.3 Output

| ID | Requirement |
|----|-------------|
| FR-OUT-01 | 각 변환 결과를 `{입력값} {입력단위} = {결과값} {대상단위}` 형식으로 출력 |
| FR-OUT-02 | 소수 표시는 README 예시 수준(적절한 반올림) 유지 |

**예시**

```
입력: meter:2.5
출력:
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet      (예시 — 정확값은 TC 기준)
2.5 meter = 2.7 yard
```

---

## 6. Non-Functional Requirements

| ID | Category | Requirement |
|----|----------|-------------|
| NFR-01 | **OCP** | 새 단위 추가 시 기존 변환 로직 **수정 최소화** (확장 포인트) |
| NFR-02 | **SRP** | 입력 파싱, 변환, 출력 등 **클래스/모듈 역할 분리** |
| NFR-03 | **Testability** | 변환·입력 검증 **자동화 TC** 필수 |
| NFR-04 | **Maintainability** | 변환비율 **상수/단일 출처**로 관리 (재검색 pain 방지) |
| NFR-05 | **Runtime** | Python 3.x, `python UnitConverter.py` 단일 진입점 |

---

## 7. Business Rules

| Rule ID | Rule |
|---------|------|
| BR-01 | `1 meter = 3.28084 feet` |
| BR-02 | `1 meter = 1.09361 yard` |
| BR-03 | feet/yard 상호 변환은 meter 환산 후 적용 |
| BR-04 | 음수 길이 입력 **불허** |
| BR-05 | 미등록 단위 입력 **불허** |

---

## 8. Test Requirements

Mom Test E3("틀릴 수도") 대응 — **Test Loop 필수**.

| ID | Test Area | Cases (minimum) |
|----|-----------|-----------------|
| TR-01 | meter → feet | README 비율 일치 (예: 1m, 2.5m) |
| TR-02 | meter → yard | README 비율 일치 |
| TR-03 | feet → meter, yard | 역변환·교차 변환 |
| TR-04 | yard → meter, feet | 역변환·교차 변환 |
| TR-05 | 입력 형식 오류 | `:` 없음, 비숫자 |
| TR-06 | 입력 값 오류 | 음수 |
| TR-07 | 미지 단위 | unknown unit |

**Process:** Red (TC 작성) → Green (구현) → Refactor (OCP/SRP) → **전 TC 재실행**

---

## 9. Success Metrics

| Metric | Target | Source |
|--------|--------|--------|
| 변환 정확도 | README 비율과 TC **100% 일치** | SC1 |
| TC 통과율 | **100%** pass | SC2 |
| 비율 재탐색 | Phase 1 구현·검증 중 **0회** (코드·TC에 고정) | SC3, E2 |
| CLI 데모 | `meter:2.5` **1회 실행**으로 feet·yard 확인 | SC3 |

---

## 10. Architecture Notes (Phase 1)

초안 — 구현 세션에서 구체화.

```
UnitConverter.py (entry)
├── InputParser      — FR-IN-*, SRP
├── UnitRegistry     — meter/feet/yard, BR-*, NFR-04
├── Converter        — FR-CV-*, OCP 확장점
└── OutputFormatter  — FR-OUT-*

tests/
└── test_converter.py — TR-*
```

- **OCP:** `UnitRegistry` / 전략 패턴으로 단위 추가 시 Converter 변경 최소화
- **NFR-04:** 비율 상수 `UnitRegistry` 또는 설정 모듈 **단일 출처**

---

## 11. Milestones

| Phase | Scope | Deliverable |
|-------|-------|-------------|
| **Phase 1** (현재 PRD) | meter/feet/yard, 검증, OCP/SRP, TC | SC1~SC3 충족 CLI |
| Phase 2 | TC + 리팩토링 안정화 | 회고·발표 |
| Phase 3 | 설정 외부화, 동적 단위, 출력 포맷 | README 추가 요구 |

---

## 12. Open Questions

| # | Question | Owner |
|---|----------|-------|
| OQ1 | 소수 반올림 자릿수 — README 예시(8.2, 2.7)와 **정밀 TC** 기준 통일? | Dev |
| OQ2 | 음수 검증 — 기존 `UnitConverter.py`에 **미구현** → PRD FR-IN-04 반영 확정? | Dev |
| OQ3 | n=1 Mom Test — **추가 인터뷰** 후 PRD scope 조정 여부 | PM/실습자 |

---

## 13. References

- [`README.md`](../README.md)
- [`Report/01.UnitConverter_ProblemDefinition_Report.md`](../Report/01.UnitConverter_ProblemDefinition_Report.md)
- [`Report/STEP1_MomTest_Report.md`](../Report/STEP1_MomTest_Report.md)
- [`Report/STEP3_Session_Workbook.md`](../Report/STEP3_Session_Workbook.md)

---

## Appendix — Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2026-06-05 | Cursor Agent | Mom Test · R-G-I-O 기반 초안 |
