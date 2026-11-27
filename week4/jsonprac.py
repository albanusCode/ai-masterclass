import json

week_report = {
    "name": "James",
    "steps": [9200, 10500, 8800, 11000, 7600],
    "protocols": ["OMAD", "2MAD", "OMAD", "Autophagy Marathon", "OMAD"]
}

data1 = json.dumps(week_report, indent=2)
print(data1)

data2 = json.loads(data1)
print(data2)