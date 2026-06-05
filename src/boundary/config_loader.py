"""Phase 3 확장점 — JSON/YAML 설정 로드. Phase 1: 기본 비율 레지스트리."""

from entity.unit_registry import UnitRegistry, create_default_registry


def load_registry() -> UnitRegistry:
    return create_default_registry()
