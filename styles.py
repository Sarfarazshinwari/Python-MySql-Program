# styles.py
APP_STYLESHEET = """
QMainWindow {
    background-color: #e0ad12;
}

QWidget {
    font-family: 'Segoe UI', Arial, sans-serif;
}

QHeaderView::section {
    background-color: #4CAF50;
    color: white;
    padding: 6px;
    border: 1px solid #388E3C;
    font-weight: bold;
}

QTableView {
    gridline-color: #C8E6C9;
    selection-background-color: #C8E6C9;
    selection-color: #000;
    background-color: white;
    alternate-background-color: #C8E6C9;
}

QTableView::item:hover {
    background-color: #838ccc;
}

QPushButton {
    background-color: #4CAF50;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #388E3C;
}

QPushButton:pressed {
    background-color: #2E7D32;
}

QPushButton#deleteButton {
    background-color: #F44336;
}

QPushButton#deleteButton:hover {
    background-color: #D32F2F;
}

QComboBox, QLineEdit, QDateEdit {
    padding: 6px;
    border: 1px solid #ccc;
    border-radius: 4px;
    background-color: white;
}

QComboBox:focus, QLineEdit:focus, QDateEdit:focus {
    border: 1px solid #4CAF50;
}

QLabel {
    color: #333;
}

QGroupBox {
    font-weight: bold;
    border: 1px solid #ddd;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 15px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top center;
    padding: 0 5px;
}
"""