my_log = {
    "steps": 9400,
    "water_glasses": 7,
    "fasting_protocol": "OMAD",
    "cold_shower": True,
    "sleep_hours": 7.0
}

# prints the values and keys

for key, value in my_log.items():
    print(key, ":" , value)

# prints only the keys

for key in my_log.keys():
    print(key)

# prints only the values

for value in my_log.values():
    print(value)

if my_log["steps"] >= 8000:
    print("Goal hit!")
else:
    print("Goal Missed!")