# Name: Soumya Sahu
# Roll Number: RU-25-11450
# Unit: 3
# Question Number: 3.2
# Title: University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
                f"{self.__class__.__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return super().display_info() + f"(HRA {self.hra_pct}%, DA {self.da_pct}%, bonus {self.bonus})"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"({self.hours_worked} hrs @ {self.hourly_rate}/hr)"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor

    def display_info(self):
        return super().display_info() + f"(stipend {self.base_salary}, attendance {self.attendance_pct}%)"


def main():
    staff = [
        FullTimeEmployee(101, "Aarav Mehta", "Computer Sc", 50000, 20, 10, 5000),
        FullTimeEmployee(102, "Priya Nair", "Mathematics", 60000, 25, 12, 8000),
        PartTimeEmployee(201, "Rohan Das", "Physics", 500, 80),
        PartTimeEmployee(202, "Sneha Rao", "Chemistry", 650, 64),
        Intern(301, "Karan Patel", "Computer Sc", 12000, 90),
        Intern(302, "Meera Iyer", "Library", 10000, 75),
    ]

    print("=" * 90)
    print("MONTHLY PAYROLL REPORT")
    print("=" * 90)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}Details  -> Salary")
    print("-" * 90)
    total = 0
    for emp in staff:  # polymorphism: same call, different behaviour
        salary = emp.calculate_salary()
        total += salary
        print(f"{emp.display_info()}  -> Salary: {salary:>10,.2f}")
    print("-" * 90)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<70}{total:>10,.2f}")

    by_type = {}
    for emp in staff:
        by_type[type(emp).__name__] = by_type.get(type(emp).__name__, 0) + emp.calculate_salary()
    print("\nExpenditure by category:")
    for k, v in by_type.items():
        print(f"  {k:<18}{v:>12,.2f}")


if __name__ == "__main__":
    main()
