# 49. Check Whether a Year Is a Century Year

print("Enter a year: ")
year = int(input())
if year % 100 == 0:
    print(f"{year} is a century year.")
else:
    print(f"{year} is not a century year.")
print()