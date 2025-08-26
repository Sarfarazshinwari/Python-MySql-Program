# database.py
import pymysql

class Database:
    def __init__(self, host="127.0.0.1", database="employee_management", user="root", password="test1234", port=3307):
        self.host = host
        self.database = database
        self.user = user
        self.password = password
        self.port = port
        self.connection = None

    def connect(self):
        """Connect to the MySQL database."""
        try:
            self.connection = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port,
                cursorclass=pymysql.cursors.DictCursor
            )
            print("Connected to MySQL database")
            return True
        except pymysql.MySQLError as e:
            print(f"Error connecting to MySQL: {e}")
            return False

    def disconnect(self):
        """Close the database connection."""
        if self.connection:
            self.connection.close()
            print("Database connection closed")

    def fetch_all(self, query, params=None):
        """Fetch multiple records from the database."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params or ())
                return cursor.fetchall()
        except pymysql.MySQLError as e:
            print(f"Error executing query: {e}")
            return []

    def execute_query(self, query, params=None):
        """Execute insert, update, delete queries."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params or ())
                self.connection.commit()
                return True
        except pymysql.MySQLError as e:
            print(f"Error executing query: {e}")
            return False

    # Department Methods
    def get_departments(self):
        return self.fetch_all("SELECT * FROM departments ORDER BY name")

    def add_department(self, name, description):
        return self.execute_query(
            "INSERT INTO departments (name, description) VALUES (%s, %s)",
            (name, description)
        )

    # Designation Methods
    def get_designations(self, department_id=None):
        if department_id:
            query = """
                SELECT d.*, dep.name AS department_name
                FROM designations d
                JOIN departments dep ON d.department_id = dep.id
                WHERE d.department_id = %s
                ORDER BY d.title
            """
            return self.fetch_all(query, (department_id,))
        else:
            query = """
                SELECT d.*, dep.name AS department_name
                FROM designations d
                JOIN departments dep ON d.department_id = dep.id
                ORDER BY d.title
            """
            return self.fetch_all(query)

    def add_designation(self, title, department_id, salary_grade):
        return self.execute_query(
            "INSERT INTO designations (title, department_id, salary_grade) VALUES (%s, %s, %s)",
            (title, department_id, salary_grade)
        )

    # Employee Methods
    def get_employees(self, department_id=None, designation_id=None):
        query = """
            SELECT e.*, d.name AS department_name, des.title AS designation_title
            FROM employees e
            LEFT JOIN departments d ON e.department_id = d.id
            LEFT JOIN designations des ON e.designation_id = des.id
        """
        params = []
        conditions = []
        if department_id:
            conditions.append("e.department_id = %s")
            params.append(department_id)
        if designation_id:
            conditions.append("e.designation_id = %s")
            params.append(designation_id)
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " ORDER BY e.first_name, e.last_name"
        return self.fetch_all(query, tuple(params))

    def add_employee(self, employee_data):
        query = """
            INSERT INTO employees 
            (first_name, last_name, email, phone, hire_date, department_id, designation_id, salary, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        return self.execute_query(query, employee_data)

    def update_employee(self, employee_id, employee_data):
        query = """
            UPDATE employees
            SET first_name=%s, last_name=%s, email=%s, phone=%s, hire_date=%s,
                department_id=%s, designation_id=%s, salary=%s, status=%s
            WHERE id=%s
        """
        return self.execute_query(query, employee_data + (employee_id,))

    def delete_employee(self, employee_id):
        return self.execute_query("DELETE FROM employees WHERE id=%s", (employee_id,))
