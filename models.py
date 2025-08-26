# models.py
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Department:
    id: int
    name: str
    description: Optional[str] = None

@dataclass
class Designation:
    id: int
    title: str
    department_id: int
    salary_grade: Optional[str] = None
    department_name: Optional[str] = None

@dataclass
class Employee:
    id: int
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    hire_date: Optional[datetime] = None
    department_id: Optional[int] = None
    designation_id: Optional[int] = None
    salary: Optional[float] = None
    status: str = "Active"
    department_name: Optional[str] = None
    designation_title: Optional[str] = None
    
    def full_name(self):
        return f"{self.first_name} {self.last_name}"