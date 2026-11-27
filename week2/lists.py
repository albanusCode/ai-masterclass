week_steps = [9200, 7400, 10500, 8800, 6900, 11000, 9600]
tracked_days = len(week_steps)

for steps in week_steps:
    if steps >= 8000:
        print(f"Today u walked: {steps}, Goal hit! ")
    else:
        print(f"Today u walked: {steps}, Goal Missed ")

print(f"Tracked days: {tracked_days} days")