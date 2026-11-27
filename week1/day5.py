steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]
minimum = 500
valid_days = 0
total_steps = 0

for step in steps:
    if step < 8000:
        print("Missed Target!")
    elif step < minimum:
        print(f"Skipping {step} (below minimum)")
        continue
    else:
        print("Target hit")
    valid_days += 1
    total_steps += step

consecutive_days = 0
i = 0

while i < len(steps):
    if steps[i] < 8000:
        break
    consecutive_days += 1
    i += 1

print(f"\nValid days: {valid_days}")
print(f"Total steps (of valid days): {total_steps}")
print(f"Average: {total_steps // valid_days}")
print(f"You had {consecutive_days} consecutive days before your first miss!")