from __future__ import annotations

import sys

from PyQt6.QtWidgets import QApplication

from db import RecipeDatabase
from ui_main_window import MainWindow

def main():
    app = QApplication(sys.argv)

    db = RecipeDatabase() # единый объект доступа к SQLite-базе
    # единый объект доступа к SQLite-базе
    window = MainWindow(db)
    window.show()

    app.aboutToQuit.connect(db.close)
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
