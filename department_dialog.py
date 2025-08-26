# department_dialog.py
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QTabWidget,
    QLineEdit, QComboBox, QTextEdit, QPushButton, QListWidget,
    QListWidgetItem, QMessageBox, QWidget, QSplitter
)
from PySide6.QtCore import Qt
from database import Database

class DepartmentDialog(QDialog):
    def __init__(self, parent=None, db=None):
        super().__init__(parent)
        self.db = db
        self.setup_ui()
        self.load_departments()
        self.setWindowTitle("Manage Departments & Designations")
        self.resize(600, 400)
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        self.tabs = QTabWidget()
        
        # Departments tab
        dept_tab = QWidget()
        dept_layout = QVBoxLayout(dept_tab)
        
        dept_form = QFormLayout()
        self.dept_name_edit = QLineEdit()
        dept_form.addRow("Department Name:", self.dept_name_edit)
        
        self.dept_desc_edit = QTextEdit()
        self.dept_desc_edit.setMaximumHeight(100)
        dept_form.addRow("Description:", self.dept_desc_edit)
        
        dept_buttons = QHBoxLayout()
        self.add_dept_button = QPushButton("Add Department")
        self.add_dept_button.clicked.connect(self.add_department)
        dept_buttons.addWidget(self.add_dept_button)
        
        dept_layout.addLayout(dept_form)
        dept_layout.addLayout(dept_buttons)
        
        self.dept_list = QListWidget()
        self.dept_list.itemSelectionChanged.connect(self.on_dept_selected)
        dept_layout.addWidget(self.dept_list)
        
        self.tabs.addTab(dept_tab, "Departments")
        
        # Designations tab
        des_tab = QWidget()
        des_layout = QVBoxLayout(des_tab)
        
        des_form = QFormLayout()
        self.des_name_edit = QLineEdit()
        des_form.addRow("Designation Title:", self.des_name_edit)
        
        self.des_dept_combo = QComboBox()
        des_form.addRow("Department:", self.des_dept_combo)
        
        self.des_grade_edit = QLineEdit()
        des_form.addRow("Salary Grade:", self.des_grade_edit)
        
        des_buttons = QHBoxLayout()
        self.add_des_button = QPushButton("Add Designation")
        self.add_des_button.clicked.connect(self.add_designation)
        des_buttons.addWidget(self.add_des_button)
        
        des_layout.addLayout(des_form)
        des_layout.addLayout(des_buttons)
        
        self.des_list = QListWidget()
        des_layout.addWidget(self.des_list)
        
        self.tabs.addTab(des_tab, "Designations")
        
        layout.addWidget(self.tabs)
        
        # Close button
        close_button = QPushButton("Close")
        close_button.clicked.connect(self.accept)
        layout.addWidget(close_button)
    
    def load_departments(self):
        departments = self.db.get_departments()
        self.dept_list.clear()
        self.des_dept_combo.clear()
        
        self.des_dept_combo.addItem("Select Department", -1)
        for dept in departments:
            self.dept_list.addItem(f"{dept['name']} - {dept['description'] or 'No description'}")
            self.des_dept_combo.addItem(dept['name'], dept['id'])
        
        self.load_designations()
    
    def load_designations(self):
        designations = self.db.get_designations()
        self.des_list.clear()
        for des in designations:
            self.des_list.addItem(f"{des['title']} ({des['department_name']}) - Grade: {des['salary_grade']}")
    
    def on_dept_selected(self):
        # You could implement editing of departments here
        pass
    
    def add_department(self):
        name = self.dept_name_edit.text().strip()
        description = self.dept_desc_edit.toPlainText().strip()
        
        if not name:
            QMessageBox.warning(self, "Input Error", "Department name is required!")
            return
        
        if self.db.add_department(name, description):
            QMessageBox.information(self, "Success", "Department added successfully!")
            self.dept_name_edit.clear()
            self.dept_desc_edit.clear()
            self.load_departments()
        else:
            QMessageBox.critical(self, "Error", "Failed to add department!")
    
    def add_designation(self):
        title = self.des_name_edit.text().strip()
        department_id = self.des_dept_combo.currentData()
        salary_grade = self.des_grade_edit.text().strip()
        
        if not title:
            QMessageBox.warning(self, "Input Error", "Designation title is required!")
            return
        
        if department_id == -1:
            QMessageBox.warning(self, "Input Error", "Please select a department!")
            return
        
        if self.db.add_designation(title, department_id, salary_grade):
            QMessageBox.information(self, "Success", "Designation added successfully!")
            self.des_name_edit.clear()
            self.des_grade_edit.clear()
            self.load_designations()
        else:
            QMessageBox.critical(self, "Error", "Failed to add designation!")