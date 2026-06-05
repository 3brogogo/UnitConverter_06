
## Unit Converter (Python)
![unit-converter](./unit-converter.jpg)

### Overview
- 사용자가 입력한 길이(`단위:값`)를 기반으로, 해당 값을 다른 모든 단위로 변환해 출력하는 프로그램.
- 새로운 단위를 추가할 때 기존 코드의 변경이 최소화되도록 설계한다.
- 각 단위 변환 로직은 테스트 코드로 검증한다.

---

### 현재 구현 상태 (2026-06-05)

| 항목 | 상태 |
|------|------|
| **Phase 1** | ECB Harness + meter/feet/yard 변환 + 입력 검증 + CLI ✅ |
| **Dual-Track TDD** | Red → Green → **Refactor** 진행 중 |
| **D-LOC-01** | RED 스켈레톤 + **D-LOC-01-02 GREEN** ✅ (row-major 결과 맵) |
| **D-SOL-01** | **GREEN** ✅ + Golden Master matched (`solve_step_a`, FR-OUT-01) |
| **REFACTOR** | Smell Scan 완료 (Report 06) — `/refactor-safe` 대기 |
| **GUI (선택)** | PyQt6 `--gui` / `-g` 진입점 (`src/boundary/gui.py`) |
| **pytest** | **19 passed** (Phase 1: 17 + D-LOC-01: 1 + D-SOL-01: 1) |
| **현재 브랜치** | `refactoring` |
| **GitHub PR** | [`green` → `red` #4](https://github.com/3brogogo/UnitConverter_06/pull/4) |

**Phase 1 범위 완료 · Phase 2 진행 중:** 설정 외부화(JSON/YAML), 동적 단위 등록(cubit), JSON/CSV 출력은 **미구현** (아래 추가 요구사항 참고).

---

### 설치 및 실행

```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
venv\Scripts\activate

# 가상환경 활성화 (macOS/Linux)
source venv/bin/activate

# 개발 의존성 설치 (editable)
python -m pip install -e ".[dev]"

# GUI 의존성 (선택)
python -m pip install -e ".[gui]"

# CLI 실행
python UnitConverter.py

# GUI 실행 (PyQt6 필요)
python UnitConverter.py --gui

# 테스트 실행
python -m pytest

# 가상환경 비활성화
deactivate
```

**입력 예시**
```
meter:2.5
```
**출력 예시**
```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

---

### 프로젝트 구조 (ECB)

```
UnitConverter_06/
├── UnitConverter.py          # 진입점 → boundary.cli
├── src/
│   ├── entity/               # 변환 도메인 (OCP/SRP)
│   │   ├── length_unit.py    # LengthUnit Protocol, RatioLengthUnit
│   │   ├── unit_registry.py  # 단위 등록·조회, METER_TO_* SSOT
│   │   ├── converter.py      # meter 기준 전 단위 변환
│   │   ├── constants.py      # ROW_MAJOR_AXES, DECIMAL_PLACES (SSOT)
│   │   ├── blank_coords.py   # find_blank_coords() — 결과 맵 완전성
│   │   └── sol.py            # solve_step_a() — FR-OUT-01 Step A (D-SOL-01)
│   ├── control/              # 유스케이스·입력 검증
│   │   ├── input_parser.py
│   │   └── convert_length.py
│   └── boundary/             # CLI·GUI·출력·설정
│       ├── cli.py
│       ├── gui.py            # PyQt6 GUI (선택)
│       ├── output_formatter.py
│       └── config_loader.py
├── tests/
│   ├── _approval.py          # Golden Master 헬퍼
│   ├── golden/               # approved 기준 파일
│   ├── entity/               # Track B — 변환·OCP·D-LOC-01·D-SOL-01
│   ├── control/              # 입력 파싱·검증
│   └── boundary/             # Track A — CLI 통합
├── docs/PRD.md
└── Report/                   # Mom Test · 구현 · RED/GREEN 진행 보고
```

**레이어 의존 규칙:** `entity` ← `control` ← `boundary` (entity는 control/boundary import 금지)

---

### 기본 요구사항

1. 사용자 입력 예시:
   ```
   meter:2.5
   ```
   → 출력:
   ```
   2.5 meter = 8.2 feet
   2.5 meter = 2.7 yard
   ...
   ```

2. 현재 지원 단위:
   - meter
   - feet
   - yard

3. 새로운 단위가 추가될 때도 기존 코드의 변경이 최소화되도록 할 것.
   - `LengthUnit` 구현 + `UnitRegistry.register()` 로 확장 (OCP TC 포함)

4. 각 단위 간 변환이 정확히 계산되도록 테스트 코드를 작성할 것.

### 비즈니스 로직
- `1 meter = 3.28084 feet`
- `1 meter = 1.09361 yard`
- feet/yard 간의 비율은 meter 기준으로 계산.
- 비율 상수 SSOT: `src/entity/unit_registry.py`
- `to_all_units` 결과 키 순서: `(meter, feet, yard)` row-major — `src/entity/constants.py`

### 품질 요구사항
- OCP를 만족하는 설계
- SRP를 만족하는 클래스 구성
- 입력 값 검증 (음수, 잘못된 형식, 없는 단위)
- Dual-Track TDD: Red → Green → Refactor

---

### 테스트

| 트랙 | 파일 | 내용 |
|------|------|------|
| Track B (entity) | `tests/entity/test_converter.py` | meter/feet/yard 변환, OCP 확장 |
| Track B (entity) | `tests/entity/test_d_loc_01.py` | D-LOC-01 row-major·blank 없음 |
| Track B (entity) | `tests/entity/test_d_sol_01.py` | D-SOL-01 Step A 솔루션 텍스트·Golden |
| Control | `tests/control/test_input_parser.py` | 파싱·음수·형식 검증 |
| Track A (boundary) | `tests/boundary/test_cli.py` | CLI 통합·오류 메시지 |

```bash
# 전체
python -m pytest

# D-LOC-01만
python -m pytest tests/entity/test_d_loc_01.py -v

# D-SOL-01 + Golden
python -m pytest tests/entity/test_d_sol_01.py -v
```

---

### Git 브랜치 (Dual-Track TDD)

| 브랜치 | 용도 |
|--------|------|
| `main` | Mom Test·PRD 문서 |
| `spec` / `staging` | Phase 1 ECB 구현 |
| `red` | RED 테스트 스켈레톤 |
| `green` | GREEN 최소 구현 (D-LOC-01-02, D-SOL-01 + Golden) |
| `refactoring` | REFACTOR Smell Scan · GUI · `/refactor-safe` 대기 |

---

### 문서

| 문서 | 설명 |
|------|------|
| [`docs/PRD.md`](docs/PRD.md) | 제품 요구사항 |
| [`Report/02.UnitConverter_Implementation_Progress_Report.md`](Report/02.UnitConverter_Implementation_Progress_Report.md) | Phase 1 구현 보고 |
| [`Report/03.UnitConverter_RED_D_LOC_01_Report.md`](Report/03.UnitConverter_RED_D_LOC_01_Report.md) | D-LOC-01 RED |
| [`Report/04.UnitConverter_GREEN_D_LOC_01_Report.md`](Report/04.UnitConverter_GREEN_D_LOC_01_Report.md) | D-LOC-01 GREEN |
| [`Report/05.UnitConverter_GREEN_D_SOL_01_Report.md`](Report/05.UnitConverter_GREEN_D_SOL_01_Report.md) | D-SOL-01 GREEN + Golden Master |
| [`Report/06.UnitConverter_REFACTOR_Smell_Report.md`](Report/06.UnitConverter_REFACTOR_Smell_Report.md) | REFACTOR Smell Scan |
| [`Prompting/`](Prompting/) | Cursor Agent Transcript |

---

### 추가 요구사항 *(Phase 1 범위 밖 — 미구현)*

- **설정 외부화**
   - 변환 비율을 외부 설정 파일(JSON/YAML)에서 로드
- **동적으로 단위와 비율을 등록할 수 있도록 한다**
   - 사용자 입력으로 `1 cubit = 0.4572 meter`를 등록하고 사용 가능
- **출력 포맷 선택 기능**
   - JSON / CSV / 표 형태 출력


## 생성형AI를 활용한 Activities (6 시간)

1. 문제 코드 및 기본 요구사항 분석 (0.5시간)
   - 기본 코드구조, 로직 이해
2. 기본 요구사항 및 품질 요구사항 구현 (2시간)
   - OCP를 만족하는 인터페이스 구현
   - SRP를 만족하도록 클래스 구현
   - 입력값 검증을 위한 구현
3. TC 구현 (0.5시간)
   - 단위변환 기능 검증 및 입력 값 검증 TC 작성
4. 추가 요구사항 구현 (2시간)
   - 3개 요구사항 구현 및 TC 작성
5. 회고 및 발표 (1시간)
   - 실습 목표와 달성도
   - AI를 어떻게 활용했나? 도움이 된 순간과 한계는?
   - TC를 추가해보면서 개선에 미친 영향, TC 작성 팁
   - 클린코드와 리팩토링에서 느낀 장점과 어려운점
