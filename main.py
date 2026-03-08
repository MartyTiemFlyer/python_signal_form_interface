import sys

import PyQt5.QtWidgets as Qt


class PiSynthPatcher(Qt.QMainWindow):
    def __init__(self):
        super().__init__()


if __name__ == '__main__':
    app = Qt.QApplication([])
    window = PiSynthPatcher()
    window.show()
    sys.exit(app.exec_())