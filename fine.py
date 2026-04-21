import math
def calculate_fine(days_used, allowed):
    fine = 0
    if days_used > allowed:
        extra_days = days_used - allowed
        for day in range(1, extra_days + 1):
            week = (day - 1) // 7 + 1
            fine += 10 * math.factorial(week)
    return fine