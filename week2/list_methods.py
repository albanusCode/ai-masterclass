steps = [8800, 6500, 11000, 9200, 7300]

# Adding 10500 to the end of the list
steps.append(10500)
print(steps)

# Removing 6500 from the list
steps.remove(6500)
print(steps)

# Sorting from highest to the lowest
steps.sort()
print(steps)

count = 0
for step in steps:
    if step > 9000:
        count += 1
print(f"You had {count} days that exceeded 9000 steps")