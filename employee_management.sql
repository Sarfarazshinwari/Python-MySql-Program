CREATE DATABASE IF NOT EXISTS employee_management;
USE employee_management;

CREATE TABLE IF NOT EXISTS departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE IF NOT EXISTS designations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL UNIQUE,
    department_id INT,
    salary_grade VARCHAR(10),
    FOREIGN KEY (department_id) REFERENCES departments(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    hire_date DATE,
    department_id INT,
    designation_id INT,
    salary DECIMAL(10, 2),
    status ENUM('Active', 'Inactive') DEFAULT 'Active',
    FOREIGN KEY (department_id) REFERENCES departments(id),
    FOREIGN KEY (designation_id) REFERENCES designations(id)
);

-- Insert sample data
INSERT INTO departments (name, description) VALUES 
('HR', 'Human Resources Department'),
('IT', 'Information Technology Department'),
('Finance', 'Finance and Accounting Department');

INSERT INTO designations (title, department_id, salary_grade) VALUES
('HR Manager', 1, 'G7'),
('Recruiter', 1, 'G5'),
('IT Manager', 2, 'G8'),
('Software Developer', 2, 'G6'),
('Finance Manager', 3, 'G8'),
('Accountant', 3, 'G5');

INSERT INTO employees (first_name, last_name, email, phone, hire_date, department_id, designation_id, salary, status) VALUES
('John', 'Doe', 'john.doe@company.com', '123-456-7890', '2020-01-15', 1, 1, 75000.00, 'Active'),
('Jane', 'Smith', 'jane.smith@company.com', '123-456-7891', '2019-03-20', 2, 3, 85000.00, 'Active'),
('Robert', 'Johnson', 'robert.johnson@company.com', '123-456-7892', '2021-07-10', 2, 4, 65000.00, 'Active'),
('Sarah', 'Williams', 'sarah.williams@company.com', '123-456-7893', '2018-05-05', 3, 5, 80000.00, 'Active');

use employee_management;


