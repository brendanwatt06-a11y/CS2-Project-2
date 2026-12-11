from PyQt6.QtWidgets import QApplication
from logic import gui
import sys

def main() -> None:
    '''Main function to run Hangman'''
    app = QApplication(sys.argv)
    windows = gui()
    windows.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
