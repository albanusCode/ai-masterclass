def weekly_report(name, steps_list, goal=8000):
    hit_count = 0
    for step in  steps_list:
        if step >= goal:
            hit_count += 1
        average = round(sum(steps_list)/len(steps_list), 2)
    print(f"Name: {name} - Days done: {len(steps_list)} Target days: {hit_count} Average steps: {average}")

weekly_report("James", [9200, 7500, 10500, 8800, 6900, 11000, 9600])
weekly_report("Sandra", [10000, 10200, 9800, 11000, 10500], goal=10000)