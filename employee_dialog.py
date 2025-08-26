# employee_dialog.py
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, 
    QLineEdit, QComboBox, QDateEdit, QDoubleSpinBox, 
    QPushButton, QMessageBox, QLabel
)
from PySide6.QtCore import Qt, QDate
from database import Database

class EmployeeDialog(QDialog):
    def __init__(self, parent=None, employee=None, db=None):
        super().__init__(parent)
        self.employee = employee
        self.db = db
        self.setup_ui()
        self.load_data()
        
        if employee:
            self.setWindowTitle("Edit Employee")
            self.populate_fields()
        else:
            self.setWindowTitle("Add Employee")
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        form_layout = QFormLayout()
        
        self.first_name_edit = QLineEdit()
        form_layout.addRow("First Name:", self.first_name_edit)
        
        self.last_name_edit = QLineEdit()
        form_layout.addRow("Last Name:", self.last_name_edit)
        
        self.email_edit = QLineEdit()
        form_layout.addRow("Email:", self.email_edit)
        
        self.phone_edit = QLineEdit()
        form_layout.addRow("Phone:", self.phone_edit)
        
        self.hire_date_edit = QDateEdit()
        self.hire_date_edit.setCalendarPopup(True)
        self.hire_date_edit.setDate(QDate.currentDate())
        form_layout.addRow("Hire Date:", self.hire_date_edit)
        
        self.department_combo = QComboBox()
        form_layout.addRow("Department:", self.department_combo)
        
        self.designation_combo = QComboBox()
        form_layout.addRow("Designation:", self.designation_combo)
        
        self.salary_spin = QDoubleSpinBox()
        self.salary_spin.setRange(0, 1000000)
        self.salary_spin.setPrefix("$ ")
        self.salary_spin.setDecimals(2)
        form_layout.addRow("Salary:", self.salary_spin)
        
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Active", "Inactive"])
        form_layout.addRow("Status:", self.status_combo)
        
        layout.addLayout(form_layout)
        
        button_layout = QHBoxLayout()
        self.save_button = QPushButton("Save")
        self.save_button.clicked.connect(self.accept)
        button_layout.addWidget(self.save_button)
        
        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_button)
        
        layout.addLayout(button_layout)
        
        self.department_combo.currentIndexChanged.connect(self.update_designations)
    
    def load_data(self):
        departments = self.db.get_departments()
        self.department_combo.clear()
        self.department_combo.addItem("Select Department", -1)
        for dept in departments:
            self.department_combo.addItem(dept['name'], dept['id'])
    
    def update_designations(self):
        department_id = self.department_combo.currentData()
        self.designation_combo.clear()
        
        if department_id and department_id != -1:
            designations = self.db.get_designations(department_id)
            self.designation_combo.addItem("Select Designation", -1)
            for des in designations:
                self.designation_combo.addItem(des['title'], des['id'])
        else:
            self.designation_combo.addItem("Select Department First", -1)
    
    def populate_fields(self):
        if not self.employee:
            return
            
        self.first_name_edit.setText(self.employee['first_name'])
        self.last_name_edit.setText(self.employee['last_name'])
        self.email_edit.setText(self.employee['email'])
        self.phone_edit.setText(self.employee['phone'] or "")
        
        if self.employee['hire_date']:
            hire_date = QDate.fromString(self.employee['hire_date'], Qt.ISODate)
            self.hire_date_edit.setDate(hire_date)
        
        # Set department
        dept_index = self.department_combo.findData(self.employee['department_id'])
        if dept_index >= 0:
            self.department_combo.setCurrentIndex(dept_index)
            # Update designations before setting the designation
            self.update_designations()
            des_index = self.designation_combo.findData(self.employee['designation_id'])
            if des_index >= 0:
                self.designation_combo.setCurrentIndex(des_index)
        
        self.salary_spin.setValue(float(self.employee['salary'] or 0))
        
        status_index = self.status_combo.findText(self.employee['status'])
        if status_index >= 0:
            self.status_combo.setCurrentIndex(status_index)
    
    def get_data(self):
        data = (
            self.first_name_edit.text(),
            self.last_name_edit.text(),
            self.email_edit.text(),
            self.phone_edit.text(),
            self.hire_date_edit.date().toString(Qt.ISODate),
            self.department_combo.currentData() if self.department_combo.currentData() != -1 else None,
            self.designation_combo.currentData() if self.designation_combo.currentData() != -1 else None,
            self.salary_spin.value(),
            self.status_combo.currentText()
        )
        return data