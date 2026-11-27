week_log = [
    {"day": "Monday",    "steps": 9200,  "protocol": "OMAD"},
    {"day": "Tuesday",   "steps": 10500, "protocol": "2MAD"},
    {"day": "Wednesday", "steps": 8800,  "protocol": "OMAD"},
    {"day": "Thursday",  "steps": 11000, "protocol": "Autophagy Marathon"},
    {"day": "Friday",    "steps": 7600,  "protocol": "OMAD"},
]

count = 0
for log in week_log:
    print(f'{log["day"]}-{log["steps"]}-{log["protocol"]}')
    count += log["steps"]

average = count/len(week_log)
print(f'average steps through out the week is: {average}')