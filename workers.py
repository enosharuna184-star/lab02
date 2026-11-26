employee_name = input("Enter the name of the employee:")
daily_wages = int(input("Enter the wages:"))
working_days = int(input("Enter the number of days:"))

Total_wages = daily_wages * working_days

Total_wages = Total_wages + 200

print("-----Workers Payments----")
print("Employee name", employee_name)
print("Daily wages", daily_wages)
print("Total wages payable", Total_wages)