import io
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QDoubleSpinBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from boundary.cli import run


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Unit Converter")
        self.setMinimumWidth(420)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        input_row = QHBoxLayout()
        input_row.addWidget(QLabel("Unit:"))
        self._unit_combo = QComboBox()
        self._unit_combo.addItems(["meter", "feet", "yard"])
        input_row.addWidget(self._unit_combo)

        input_row.addWidget(QLabel("Value:"))
        self._value_spin = QDoubleSpinBox()
        self._value_spin.setRange(0.0, 1_000_000.0)
        self._value_spin.setDecimals(4)
        self._value_spin.setValue(2.5)
        self._value_spin.setSingleStep(0.1)
        self._value_spin.editingFinished.connect(self._on_convert)
        input_row.addWidget(self._value_spin)

        self._convert_btn = QPushButton("Convert")
        self._convert_btn.clicked.connect(self._on_convert)
        input_row.addWidget(self._convert_btn)
        layout.addLayout(input_row)

        self._error_label = QLabel()
        self._error_label.setStyleSheet("color: #c0392b;")
        self._error_label.setWordWrap(True)
        layout.addWidget(self._error_label)

        layout.addWidget(QLabel("Results:"))
        self._output = QTextEdit()
        self._output.setReadOnly(True)
        self._output.setPlaceholderText("Conversion results appear here.")
        layout.addWidget(self._output)

    def _on_convert(self) -> None:
        unit = self._unit_combo.currentText()
        value = self._value_spin.value()
        stdout = io.StringIO()
        exit_code = run(f"{unit}:{value}", stdout=stdout)
        text = stdout.getvalue().strip()

        if exit_code == 0:
            self._error_label.clear()
            self._output.setPlainText(text)
        else:
            self._output.clear()
            self._error_label.setText(text)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
