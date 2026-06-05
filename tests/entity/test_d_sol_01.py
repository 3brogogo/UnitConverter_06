"""FR-SOL-01 · Test ID D-SOL-01 — solve_step_a Step A solution text (entity, Logic Track)."""

from entity.sol import solve_step_a

from tests._approval import assert_matches_golden

_GOLDEN_STEP_A = "tests/golden/d_sol_01_g1_step_a.approved.txt"


def test_d_sol_01_step_a_success(g1_converter):
    # Given: G1 — meter 소스 2.5, row-major 변환 맵
    # When: solve_step_a("meter", 2.5, to_all_units(...))
    # Then: FR-OUT-01 3행 솔루션 텍스트 (row-major)
    conversions = g1_converter.to_all_units("meter", 2.5)
    result = solve_step_a("meter", 2.5, conversions)
    assert result.splitlines() == [
        "2.5 meter = 2.5 meter",
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]
    assert_matches_golden(result, _GOLDEN_STEP_A)
