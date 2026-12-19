# 39. Convert Days into Years, Months and Days

print("Enter number of days: ")
total_days = int(input())
years = total_days // 365
remaining_days = total_days % 365
months = remaining_days // 30
days = remaining_days % 30
print(f"{total_days} days is equal to {years} years, {months} months, and {days} days.")