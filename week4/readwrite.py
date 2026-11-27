import io
# f = open("daily_log.txt", "r")

# lines = f.readlines() #helps read line by line

# print(f"Number of lines: {len(lines)}")
# print()
# for line in lines:
#     line = line.strip()  # Remove newline character at end and white spaces
#     print("Line:", line)

#writing in an existing file
# with open("daily_log.txt", "a") as f:
#     f.write("Steps: 9200\n")
#     f.write("Water: 8 glasses\n")
#     f.write("Protocol: OMAD\n")
#     f.write("Cold shower: Yes\n")

# log = {}
# f = open("daily_log.txt", "r")
# for line in f:
#     line = line.strip()
#     if ":" in line:
#         key, value = line.split(":", 1)
#         log[key.strip()] = value.strip()

# print("Parsed log:")
# for key, value in log.items():
#     print(f"  {key}: {value}")



with open("daily_log.txt", "r") as file:
    goal = 8000
    days_hit = 0
    for line in file:
        line = line.strip()
        if ":" in line:
            day, steps = line.split(":", 1)
            if int(steps) >= 8000:
                status = "Goal hit"
                days_hit += 1
            else:
                status = "Goal Missed"
            
        print(f"{day} : {steps} steps")
print(f"\nGoal hit in {days_hit}/7\n")