# Employee Data
employee_data = [
 1121, "Jackie Grainger", 22.22,
 1122, "Jignesh Thrakkar", 25.25,
 1127, "Dion Green", 28.75, False,
 24.32, 1132, "Jacob Gerber",
 "Sarah Sanderson", 23.45, 1137, True,
 "Brandon Heck", 1138, 25.84, True,
 1152, "David Toma", 22.65,
 23.75, 1157, "Charles King", False,
 "Jackie Grainger", 1121, 22.22, False,
 22.65, 1152, "David Toma" 
 ]
# Sort Data for Dictionaries
employees = []
emp_ids = set()
active_emplpyee = {}

for item in employee_data:
    if isinstance(item,int) and not isinstance(item, bool):
        active_emplpyee["employee_id"] = item
    elif isinstance(item,str):
        active_emplpyee["name"] = item
    elif isinstance(item, float):
        active_emplpyee["hourly_wage"] = item

    if(
        "employee_id" in active_emplpyee
        and "name" in active_emplpyee
        and "hourly_wage" in active_emplpyee
    ):
        if active_emplpyee["employee_id"] not in emp_ids:
            employees.append(active_emplpyee)
            emp_ids.add(active_emplpyee["employee_id"])
        active_emplpyee = {}
# Hourly Wage & Benefit Calculation
for employee in employees:
    employee["total_hourly_rate"] = round(employee["hourly_wage"] * 1.3, 2)

# Unpaid Salaries
underpaid_salaries = []
for employee in employees:
    if 28.15 <= employee["total_hourly_rate"] <= 30.65:
        underpaid_salaries.append(employee)

# Calculation of Raises
company_raises = []
for employee in employees:
    hourly_rate = employee["hourly_wage"]
    if 22 <= hourly_rate < 24:
        raise_amount = hourly_rate * 0.05
    elif 24 <= hourly_rate < 26:
        raise_amount = hourly_rate * .04
    elif 26 <= hourly_rate < 28:
        raise_amount = hourly_rate * .03
    else:
        raise_amount = hourly_rate * .02
    company_raises.append({
        "name": employee["name"],
        "raise_amount": round(raise_amount, 2)
    })

# Print (3) Lists
print("Employee Dictionary List:")
print(employees)    

print("Underpaid Salaries List")
print(underpaid_salaries)

print("Company Raises List")
print(company_raises)


