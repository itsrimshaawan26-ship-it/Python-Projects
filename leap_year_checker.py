# Leap Year Checker

# This function checks if a year is a leap year.
def check_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


# Get year from the user.
year = int(input("Enter a year: "))

# Check and display the result.
if check_leap_year(year):
    print(year, "is a leap year.")
else:
    print(year, "is not a leap year.")
