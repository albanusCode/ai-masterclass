import math

# Calculator 1: BMI
def bmi_calc (weight, height):
    bmi = weight/(height**2)
    return round(bmi, 1)
    
def bmi_category(bmi):
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

# Calculator 2: Step Goal Checker
def wk_summary(steps_list, goal=8000):
    Total_steps = sum(steps_list)
    goal_hit_days = len([s for s in steps_list if s >= goal])
    average = round(sum(steps_list)/len(steps_list), 2)
    best_day = max(steps_list)
    worst = min(steps_list)
    return {
        "Total": Total_steps,
        "Successful": goal_hit_days,
        "Average": average, 
        "Best": best_day,
        "Worst": worst
    }
list = [10000, 30303, 40504, 958695, 8575, 84484]
result = wk_summary(list)
for key, value in result.items():
    print(f"{key} : {value}")


# Calculator 3: Calorie Estimate
def estimate_calories(steps, calories_per_step=0.04):
    calories = steps * calories_per_step
    return math.floor(calories)

# Calculator 4: Days on Protocol
def protocol_summary(protocol_list):
    unique = list(set(protocol_list))
    summary = {}
    for p in unique:
        summary[p] = protocol_list.count(p)
    return summary