# UnitConverter_06 — 세션 3 워크북 (Mom Test → R-G-I-O)

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_06 |
| **순서** | 2 — Mom Test → 세션 3 산출물 연결 |
| **일자** | 2026-06-05 |
| **근거** | `Report/STEP1_MomTest_Report.md` |

---

## Mom Test 결과

### 페르소나

**meter / feet / yard 길이 변환을 코드로 구현하는 Python 개발자** — README 기본 요구사항(meter → feet, yard 변환, TC 검증)을 따라가는 실습자.

### 진짜 문제 (한 문장)

> **길이 단위 변환 코드를 작성할 때, 변환비율을 작업 중 바로 쓰지 못해 반복 검색으로 흐름이 끊기고, 결과를 검증하지 않아 정확성을 신뢰할 수 없다.**

*(솔루션 아님 — 관찰된 pain)*

### Mom Test 증거 3줄

1. **1m → feet** 코드 작성 시 단위별 비율을 몰라 **막혀 멈춤** → 이후 검색으로 비율 확인 (1분 이내).
2. feet·yard 비율을 **이미 찾았어도 기억이 안 나** ~3분 **재검색** — "매번 비율 찾기"가 **짜증**.
3. 비율을 코드에 넣었지만 **결과가 맞는지 확인하지 않음** — "아마 **틀릴 수도**" 불안.

---

## 1) 주제 한 문장 (Mom Test 기반, 솔루션 최소화)

> **코딩 중 길이 변환비율(meter↔feet↔yard)을 매번/반복해서 찾느라 흐름이 끊기고, 변환 결과를 검증하지 못해 신뢰할 수 없는 상태가 된다.**

| 구분 | 내용 |
|------|------|
| **다루는 pain** | 비율 재탐색, 코딩 흐름 단절, 미검증·불신 |
| **아직 말하지 않음** | "변환기를 만든다", "설정 파일을 쓴다", "TDD 한다" |

---

## 2) R-G-I-O

| 항목 | 내용 |
|------|------|
| **R — Role (역할)** | UnitConverter_06을 구현하는 **Python 개발자**. meter/feet/yard 변환 로직과 입력 검증·테스트를 작성한다. |
| **G — Goal (목표)** | `meter:값` 입력 하나로 **feet·yard 변환 결과를 정확히** 얻고, **비율을 외부에서 다시 찾지 않아도** 코딩·실행을 이어갈 수 있다. 변환 정확성은 **테스트로 확인**한다. |
| **I — Input (입력)** | - 사용자 입력: `단위:값` (예: `meter:2.5`)<br>- 변환 기준: README 비즈니스 로직<br>&nbsp;&nbsp;`1 meter = 3.28084 feet`<br>&nbsp;&nbsp;`1 meter = 1.09361 yard`<br>- (개발 시) 기존 `UnitConverter.py` 스켈레ton·README 요구사항 |
| **O — Output (출력)** | - 실행 시: meter 입력 → **feet, yard** 등 지원 단위로 변환된 **텍스트 출력**<br>- 개발 산출: OCP/SRP를 만족하는 변환 코드 + **통과하는 TC**<br>- (세션 3 범위) 개발자가 "비율 재검색 없이" README 비율을 코드·테스트에 **고정·검증**한 상태 |

---

## 3) 성공 기준 3개 (Mom Test 증거와 연결)

| # | 성공 기준 | Mom Test 증거 연결 |
|---|-----------|-------------------|
| **SC1** | meter → feet, meter → yard 변환이 README 비율(`3.28084`, `1.09361`)과 **일치**한다. | 증거 1·2: 비율을 **코드·문서에 명시**해 매번 검색하지 않음 |
| **SC2** | 위 변환 및 입력 검증(음수·잘못된 형식·없는 단위)에 대한 **TC가 통과**한다. | 증거 3: "틀릴 수도" → **테스트로 결과 확인** (직접 눈으로 확인 대신) |
| **SC3** | `meter:2.5` 입력 실행 시 feet·yard 결과가 **한 번에 출력**되고, 개발자가 **추가 비율 검색 없이** 동작을 설명·재현할 수 있다. | 증거 2: 재검색 ~3분·짜증 → **작업 흐름 단절 제거** |

---

## 4) 표면 문제 — 이번 프로젝트(세션 3)에서 하지 않을 것

Mom Test·README **추가 요구사항** 중, **진짜 problem과 무관하거나 세션 범위 밖**인 것:

| 하지 않을 것 | 이유 |
|--------------|------|
| **모든 물리량·단위**를 아우르는 범용 변환기 | Mom Test pain은 **meter/feet/yard 길이** 한정 |
| **동적 단위 등록** (`1 cubit = 0.4572 meter`) | README 추가 요구 — **세션 3 범위 밖** |
| **설정 외부화**(JSON/YAML 로드) | 추가 요구 — SC 달성 후 **다음 세션** |
| **출력 포맷 선택**(JSON / CSV / 표) | 표면 pain(출력 형식) ≠ Mom Test **진짜 problem**(비율·검증) |
| **모니터 구매·인치↔cm 비교** 시나리오 | 이전 페르소나 — **현재 Mom Test와 무관** |
| **변환 알고리즘·수식 자체의 난이도** 해결 | Mom Test: 로직보다 **비율 탐색·미검증**이 blocker |
| **"좋은 변환기 UI/UX"** | 솔루션 선행 — pain은 **개발 중 비율·신뢰** |

---

## 8계층 — 이번 세션에서 만드는 것

세션 3에서 **만드는 계층만** 명시. (Agent / Subagent / Hook / MCP 등은 **이번 세션 제외**)

| 계층 | 이번 세션 산출 | Mom Test / R-G-I-O 연결 |
|------|----------------|-------------------------|
| **Rule** | README 품질·비즈니스 규칙을 개발 규칙으로 고정<br>• OCP: 단위 추가 시 기존 코드 최소 변경<br>• SRP: 클래스 역할 분리<br>• 입력 검증: 음수·형식·없는 단위 거부<br>• **비율 상수**: `3.28084`, `1.09361` (README 기준) | 증거 1·2: 비율을 **규칙으로 코드에 고정** → 재검색 pain 제거 |
| **Command** | 세션 3 실행 명령·작업 순서<br>1. `UnitConverter.py` 구조 분석<br>2. meter/feet/yard 변환 + 입력 검증 구현<br>3. TC 작성 → 실행 → 실패 시 수정 루프<br>4. `python UnitConverter.py` 로 `meter:2.5` 수동 확인 | G/O: 입력 → 변환 출력 + TC 통과까지 **한 흐름** |
| **(Skill)** | *(선택)* TC 작성·실행, OCP/SRP 리팩토링 가이드 — Cursor Agent Skill 또는 팀 내 체크리스트 | 증거 3: **테스트 작성 Skill**로 "틀릴 수도" → 검증 습관 |
| **Test Loop** | **Red → Green → Refactor**<br>• Red: meter→feet, meter→yard, 입력 오류 TC 먼저<br>• Green: 최소 구현으로 통과<br>• Refactor: OCP/SRP 정리 후 **TC 재실행** | SC2·증거 3: **Test Loop = Mom Test "검증 안 함"의 정면 응답** |

### 이번 세션에서 만들지 **않는** 8계층

| 계층 | 사유 |
|------|------|
| Agent | 세션 3 = **단일 CLI 프로그램** 구현 |
| Subagent | 범위 초과 |
| Hook | 세션 3 미포함 |
| MCP | 세션 3 미포함 |
| Automation | 세션 3 미포함 |

---

## 다음 액션 (세션 3 착수)

1. `UnitConverter.py` 현재 코드 읽기
2. **Rule** 확정 → 변환비율 상수·검증 규칙 코드 반영
3. **Test Loop** — TC 먼저(Red) → 구현(Green) → OCP/SRP(Refactor)
4. **Command** — `python UnitConverter.py` + 테스트 러너로 SC1~SC3 확인

---

## 참고 링크

- Mom Test: [`Report/STEP1_MomTest_Report.md`](./STEP1_MomTest_Report.md)
- Transcript: [`Prompting/STEP1_MomTest_Transcript.md`](../Prompting/STEP1_MomTest_Transcript.md)
- 요구사항: [`README.md`](../README.md)
