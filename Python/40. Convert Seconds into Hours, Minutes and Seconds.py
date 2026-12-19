# 40. Convert Seconds into Hours, Minutes and Seconds

print("Enter number of seconds: ")
total_seconds = int(input())
hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60
print(f"{total_seconds} seconds is equal to {hours} hours, {minutes} minutes, and {seconds} seconds.")