# main_window.py
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QTableView, QPushButton, QComboBox, QLabel, 
    QMessageBox, QHeaderView, QGroupBox
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon
from database import Database
from employee_dialog import EmployeeDialog
from department_dialog import DepartmentDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        if not self.db.connect():
            QMessageBox.critical(self, "Database Error", "Failed to connect to database!")
            return
        
        self.setup_ui()
        self.load_data()
        self.setWindowTitle("Employee Management System - made by Sarfaraz Hometech")
        self.setMinimumSize(QSize(800, 600))
    
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Filter section
        filter_group = QGroupBox("Filters")
        filter_layout = QHBoxLayout(filter_group)
        
        filter_layout.addWidget(QLabel("Department:"))
        self.dept_filter_combo = QComboBox()
        self.dept_filter_combo.currentIndexChanged.connect(self.apply_filters)
        filter_layout.addWidget(self.dept_filter_combo)
        
        filter_layout.addWidget(QLabel("Designation:"))
        self.des_filter_combo = QComboBox()
        self.des_filter_combo.currentIndexChanged.connect(self.apply_filters)
        filter_layout.addWidget(self.des_filter_combo)
        
        clear_filter_btn = QPushButton("Clear Filters")
        clear_filter_btn.clicked.connect(self.clear_filters)
        filter_layout.addWidget(clear_filter_btn)
        
        layout.addWidget(filter_group)
        
        # Button section
        button_layout = QHBoxLayout()
        
        self.add_btn = QPushButton("Add Employee")
        self.add_btn.clicked.connect(self.add_employee)
        button_layout.addWidget(self.add_btn)
        
        self.edit_btn = QPushButton("Edit Employee")
        self.edit_btn.clicked.connect(self.edit_employee)
        button_layout.addWidget(self.edit_btn)
        
        self.delete_btn = QPushButton("Delete Employee")
        self.delete_btn.clicked.connect(self.delete_employee)
        self.delete_btn.setObjectName("deleteButton")
        button_layout.addWidget(self.delete_btn)
        
        self.manage_dept_btn = QPushButton("Manage Departments")
        self.manage_dept_btn.clicked.connect(self.manage_departments)
        button_layout.addWidget(self.manage_dept_btn)
        
        layout.addLayout(button_layout)
        
        # Table view
        self.table = QTableView()
        self.table.setSelectionBehavior(QTableView.SelectRows)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)
    
    def load_data(self):
        # Load departments for filter
        departments = self.db.get_departments()
        self.dept_filter_combo.clear()
        self.dept_filter_combo.addItem("All Departments", -1)
        for dept in departments:
            self.dept_filter_combo.addItem(dept['name'], dept['id'])
        
        # Load designations for filter
        designations = self.db.get_designations()
        self.des_filter_combo.clear()
        self.des_filter_combo.addItem("All Designations", -1)
        for des in designations:
            self.des_filter_combo.addItem(des['title'], des['id'])
        
        self.apply_filters()
    
    def apply_filters(self):
        from PySide6.QtGui import QStandardItemModel, QStandardItem

        # Get selected filters
        department_id = self.dept_filter_combo.currentData()
        designation_id = self.des_filter_combo.currentData()

        # Fetch employees with filters
        employees = self.db.get_employees(
            department_id if department_id != -1 else None,
            designation_id if designation_id != -1 else None
        )

        # Create table model
        model = QStandardItemModel()
        model.setHorizontalHeaderLabels([
            "ID", "First Name", "Last Name", "Email", "Phone",
            "Hire Date", "Department", "Designation", "Salary", "Status"
        ])

        for emp in employees:
            # Safe conversion for hire_date
            hire_date_str = ""
            if emp.get('hire_date'):
                hire_date_str = (
                    emp['hire_date'].strftime("%Y-%m-%d") 
                    if hasattr(emp['hire_date'], 'strftime') 
                else str(emp['hire_date']))

            # Safe conversion for other nullable fields
            phone_str = emp.get('phone') or ""
            dept_str = emp.get('department_name') or ""
            desig_str = emp.get('designation_title') or ""
            salary_str = f"${emp['salary']:,.2f}" if emp.get('salary') else ""
            status_str = emp.get('status') or ""

            # Append row to model
            model.appendRow([
                QStandardItem(str(emp.get('id', ""))),
                QStandardItem(emp.get('first_name', "")),
                QStandardItem(emp.get('last_name', "")),
                QStandardItem(emp.get('email', "")),
                QStandardItem(phone_str),
                QStandardItem(hire_date_str),
                QStandardItem(dept_str),
                QStandardItem(desig_str),
                QStandardItem(salary_str),
                QStandardItem(status_str)
                ])

        # Set model to table
        self.table.setModel(model)
        self.table.setColumnHidden(0, True)  # Hide ID column
    
    def clear_filters(self):
        self.dept_filter_combo.setCurrentIndex(0)
        self.des_filter_combo.setCurrentIndex(0)
    
    def add_employee(self):
        dialog = EmployeeDialog(self, None, self.db)
        if dialog.exec():
            data = dialog.get_data()
            if self.db.add_employee(data):
                QMessageBox.information(self, "Success", "Employee added successfully!")
                self.apply_filters()
            else:
                QMessageBox.critical(self, "Error", "Failed to add employee!")
    
    def edit_employee(self):
        selection = self.table.selectionModel()
        if not selection.hasSelection():
            QMessageBox.warning(self, "Selection Error", "Please select an employee to edit!")
            return
        
        selected_row = selection.selectedRows()[0].row()
        employee_id = int(self.table.model().index(selected_row, 0).data())
        
        employees = self.db.get_employees()
        employee = next((emp for emp in employees if emp['id'] == employee_id), None)
        
        if employee:
            dialog = EmployeeDialog(self, employee, self.db)
            if dialog.exec():
                data = dialog.get_data()
                if self.db.update_employee(employee_id, data):
                    QMessageBox.information(self, "Success", "Employee updated successfully!")
                    self.apply_filters()
                else:
                    QMessageBox.critical(self, "Error", "Failed to update employee!")
    
    def delete_employee(self):
        selection = self.table.selectionModel()
        if not selection.hasSelection():
            QMessageBox.warning(self, "Selection Error", "Please select an employee to delete!")
            return
        
        reply = QMessageBox.question(
            self, "Confirm Delete", 
            "Are you sure you want to delete the selected employee?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            selected_row = selection.selectedRows()[0].row()
            employee_id = int(self.table.model().index(selected_row, 0).data())
            
            if self.db.delete_employee(employee_id):
                QMessageBox.information(self, "Success", "Employee deleted successfully!")
                self.apply_filters()
            else:
                QMessageBox.critical(self, "Error", "Failed to delete employee!")
    
    def manage_departments(self):
        dialog = DepartmentDialog(self, self.db)
        dialog.exec()
        self.load_data()  # Refresh data after managing departments