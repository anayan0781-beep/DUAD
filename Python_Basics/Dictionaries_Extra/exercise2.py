employees = [
    {"name": "Valeria", "email": "valeria@example.com", "department": "Logística"},
    {"name": "Mateo", "email": "mateo@example.com", "department": "Compras"},
    {"name": "Camila", "email": "camila@example.com", "department": "Logística"},
    {"name": "Diego", "email": "diego@example.com", "department": "Calidad"},
]
employees_by_department = {}

for employee in employees:
    department = employee["department"]

    if department not in employees_by_department:
        employees_by_department[department] = []

    employees_by_department[department].append(employee)

print(employees_by_department)
