import math
import random

def generate_week():
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    day_goal = 0
    total_steps = 0
    for day in days:
        step = random.randint(6000, 12000)
        if step >= 8000:
            day_goal += 1
        print(f"{day}: {step} steps")
        total_steps += step
    average = math.floor(total_steps/len(days))
    print(f"You had: {day_goal}/7 days above 8000.")
    print(f"You averaged: {average} steps per day")

generate_week()