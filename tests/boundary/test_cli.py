import io

import pytest

from boundary.cli import run


class TestCliSuccess:
    def test_meter_input_prints_all_units(self) -> None:
        stdout = io.StringIO()
        exit_code = run("meter:2.5", stdout=stdout)

        assert exit_code == 0
        output = stdout.getvalue()
        assert "2.5 meter = 2.5 meter" in output
        assert "2.5 meter = 8.2 feet" in output
        assert "2.5 meter = 2.7 yard" in output


class TestCliErrors:
    def test_invalid_format(self) -> None:
        stdout = io.StringIO()
        exit_code = run("meter2.5", stdout=stdout)

        assert exit_code == 1
        assert "Invalid format" in stdout.getvalue()

    def test_unknown_unit(self) -> None:
        stdout = io.StringIO()
        exit_code = run("cubit:1", stdout=stdout)

        assert exit_code == 1
        assert "Unknown unit: cubit" in stdout.getvalue()

    def test_negative_value(self) -> None:
        stdout = io.StringIO()
        exit_code = run("meter:-1", stdout=stdout)

        assert exit_code == 1
        assert "Negative value not allowed" in stdout.getvalue()
