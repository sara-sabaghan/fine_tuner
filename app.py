import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow

sys.path.append(os.path.join('UIFiles', 'assets'))


# Build UI files
def BuildUI():
    DIRS = ['UIFiles', './']
    for Dir in DIRS:
        for UiFile in os.listdir(Dir):
            if UiFile.endswith('.ui'):
                UiFile_ = UiFile[:-3]
                os.system(f"pyside6-uic {os.path.join(Dir, UiFile)} -o {os.path.join(Dir, UiFile_ + '.py')}")

BuildUI()

from main import MainWindow
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
