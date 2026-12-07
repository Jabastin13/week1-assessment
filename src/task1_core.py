def bonus(salary, rate=0.1, *extras, **options):

    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print(bonus(30000, 0.1, 500, 1000, cap=4000))

# Employee class

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# Create object
emp1 = Employee("Arun", 30000)

print(emp1.get_details())
print("Annual Salary:", emp1.annual_salary())


# Manager class inherits Employee

class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


# Create Manager object
manager1 = Manager("Priya", 80000, 5)

print(manager1.get_details())
print("Manager Annual Salary:", manager1.annual_salary())

# Custom Exception

class InvalidSalaryError(Exception):
    pass


# Employee salary validation

try:
    emp = Employee("Rahul", -500)

    print(emp.get_details())

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


    
# Custom Exception
class InvalidSalaryError(Exception):
    pass


# Employee Class
class Employee:

    def __init__(self, name, salary):

        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


# Exception Handling
try:
    emp = Employee("Rahul", -500)
    print(emp.get_details())

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


    # Employee Data

employees = [
    {"name": "Arun", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Bangalore"},
    {"name": "Divya", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "salary": 48000, "city": "Mumbai"}
]

# List Comprehension

above_50000 = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", above_50000)


# Map and Lambda - 10% Salary Raise

raised_salaries = list(
    map(lambda emp: emp["salary"] * 1.1, employees)
)

print("Raised salaries:", raised_salaries)


# For loop, continue and break

salaries = [30000, 0, 45000, 60000, 90000, 52000]

for salary in salaries:

    if salary == 0:
        continue

    if salary > 85000:
        break

    print("Processed salary:", salary)
    