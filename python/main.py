import sys
from PySide6.QtWidgets import QApplication, QPushButton
import mycpp

app = QApplication(sys.argv)

btn = QPushButton("Click me")


def on_click():
    result = mycpp.add(2, 3)
    print("Result from C++:", result)

btn.clicked.connect(on_click)
btn.resize(200, 60)
btn.show()

sys.exit(app.exec())
