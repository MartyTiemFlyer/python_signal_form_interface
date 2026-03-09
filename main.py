import sys
import PyQt5.QtWidgets as QtW
from PyQt5.QtWidgets import QLabel, QLineEdit, QFormLayout
from PyQt5.QtCore import Qt

class PiSynthPatcher(QtW.QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setStyleSheet("""
QGroupBox {
    border: 2px solid #888;
    background-color: #f5f5f5;
    border-radius: 7px;
    margin-top: 9px;
    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 3px 0 3px;
}
""")
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Pi Synth Patcher")
        self.setFixedSize(900, 600)

        central_widget = QtW.QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QtW.QVBoxLayout()

        # --- верхняя панель ---
        top_bar = QtW.QHBoxLayout()

        self.address_input = QtW.QLineEdit()
        self.port_input = QtW.QLineEdit()
        self.port_input.setFixedWidth(80)

        top_bar.addWidget(QtW.QLabel("Address:"))
        top_bar.addWidget(self.address_input)

        top_bar.addStretch()

        top_bar.addWidget(QtW.QLabel("Port:"))
        top_bar.addWidget(self.port_input)

        # --- область генераторов ---
        self.generators_layout = QtW.QVBoxLayout()

        main_layout.addLayout(top_bar)
        main_layout.addLayout(self.generators_layout)

        central_widget.setLayout(main_layout)
        
        
        gen1 = GeneratorWidget("Generator 1")
        self.generators_layout.addWidget(gen1)
        self.generators_layout.addSpacing(30) 
        gen2 = GeneratorWidget("Generator 2")
        self.generators_layout.addWidget(gen2)
        self.generators_layout.addSpacing(30) 
        gen3 = GeneratorWidget("Generator 3")
        self.generators_layout.addWidget(gen3)
        self.generators_layout.addSpacing(30) 
        
        apply_button = QtW.QPushButton("Apply")
        apply_button.setFixedSize(120, 36)
        
        button_layout = QtW.QHBoxLayout()
        
        button_layout.addWidget(apply_button)
        
        main_layout.addStretch()
        main_layout.addLayout(button_layout)


class GeneratorWidget(QtW.QGroupBox):
    def __init__(self, title="Generator"):
        super().__init__(title)

        layout = QtW.QHBoxLayout()
        layout.setAlignment(Qt.AlignLeft) 
        layout.setContentsMargins(30, 35, 30, 35)
        layout.setSpacing(5)

        # Диапазон
        self.range_box = QtW.QComboBox()
        self.range_box.addItems(["LO", "16'", "8'", "4'", "2'"])
        self.range_box.setCurrentText("8'")
        self.range_box.setFixedWidth(80)

        # Форма
        self.waveform_box = QtW.QComboBox()
        self.waveform_box.addItems(["Sine", "Triangle", "Saw", "Square"])
        self.waveform_box.setCurrentText("Sine")
        self.waveform_box.setFixedWidth(120)

        # Сдвиг
        self.shift_slider = QtW.QSlider(Qt.Horizontal)
        self.shift_slider.setRange(-100, 100)
        self.shift_slider.setValue(0)
        self.shift_slider.setFixedWidth(170)

        self.shift_value = QtW.QLabel("0.00")
        self.shift_value.setFixedWidth(50)

        # Громкость
        self.volume_slider = QtW.QSlider(Qt.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(100)
        self.volume_slider.setFixedWidth(150)

        self.volume_value = QtW.QLabel("1.00")
        self.volume_value.setFixedWidth(50)

        # сигналы
        self.shift_slider.valueChanged.connect(self.update_shift)
        self.volume_slider.valueChanged.connect(self.update_volume)

        layout.addWidget(QtW.QLabel("Range"))
        layout.addWidget(self.range_box)

        layout.addWidget(QtW.QLabel("Wave"))
        layout.addWidget(self.waveform_box)

        layout.addWidget(QtW.QLabel("Shift"))
        layout.addWidget(self.shift_slider)
        layout.addWidget(self.shift_value)

        layout.addWidget(QtW.QLabel("Volume"))
        layout.addWidget(self.volume_slider)
        layout.addWidget(self.volume_value)

        self.setLayout(layout)

    def update_shift(self, value):
        self.shift_value.setText(f"{value/100:.2f}")

    def update_volume(self, value):
        self.volume_value.setText(f"{value/100:.2f}")


if __name__ == '__main__':
    app = QtW.QApplication([])
    window = PiSynthPatcher()
    window.show()
    sys.exit(app.exec_())