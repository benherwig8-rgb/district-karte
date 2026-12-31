"""Die Karte der Insel als eigenes Programm: zeigt plan/gehirn.html in einem Fenster, ohne Internet. F11 schaltet Vollbild um."""
import ctypes
import os
import sys
from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QColor, QIcon, QKeySequence, QShortcut
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QApplication, QMessageBox

ORT = Path(__file__).resolve().parent
SEITE = ORT / "plan" / "gehirn.html"


def fenster():
    v = QWebEngineView()
    v.setWindowTitle("DISTRICT Ø Karte")
    v.resize(1500, 950)
    v.setContextMenuPolicy(Qt.NoContextMenu)
    v.page().setBackgroundColor(QColor("#11222a"))  # sonst blitzt es beim Öffnen weiß
    v.setUrl(QUrl.fromLocalFile(str(SEITE)))
    QShortcut(QKeySequence("F11"), v, lambda: v.showMaximized() if v.isFullScreen() else v.showFullScreen())
    return v


def main():
    if os.name == "nt":  # eigenes Symbol in der Taskleiste statt dem von Python
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("DistrictZero.Karte")
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(ORT / "karte.ico")))
    app.styleHints().setColorScheme(Qt.ColorScheme.Dark)  # dunkle Titelleiste
    if not SEITE.exists():
        QMessageBox.critical(None, "DISTRICT Ø Karte", f"Die Karte fehlt: {SEITE}")
        return 1
    v = fenster()
    v.showMaximized()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
