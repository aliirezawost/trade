import sys
from PySide6.QtWidgets import QApplication
from src.ui.main_window import MainWindow
from src.core.database import db_manager
from src.core.logger import logger
from PySide6.QtCore import Qt

def main():
    logger.info("Starting Trading Analyzer Application...")
    db_manager.get_session()
    
    app = QApplication(sys.argv)
    app
    
    window = MainWindow()
    window.show()
    
    logger.info("Application UI loaded successfully.")
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
