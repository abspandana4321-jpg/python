def check_intern_eligibility(age, percentage):
    if age >= 18 and percentage >= 60:
        return "Eligible: Age is 18 or above and percentage is 60 or more."
    else:
        reason = "Not eligible due to "
        if age < 18:
            reason += "age below 18 "
        if percentage < 60:
            reason += "and percentage below 60"
        return reason


age = int(input("Enter candidate age: "))
percentage = float(input("Enter candidate percentage: "))

result = check_intern_eligibility(age, percentage)
print(result)