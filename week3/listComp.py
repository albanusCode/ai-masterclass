people = [
    {"name": "James",   "steps": [9200, 10500, 8800, 11000, 7600, 9400, 10200]},
    {"name": "Sandra",  "steps": [7000, 7500, 6800, 8000, 7200, 8500, 7800]},
    {"name": "Mwangi",  "steps": [10000, 11500, 9800, 12000, 10500, 11000, 10800]},
    {"name": "Patrick", "steps": [8500, 9000, 8800, 9200, 8600, 9400, 9100]},
]

# (1) build a list of all step counts that are above 10,000 from any person.

ten_k_steps = [s for p in people for s in p["steps"] if s >= 10000]
print(ten_k_steps)

# (2) build a list of names of people whose average steps for the week is above 9,000.

av_abv9k = [p["name"] for p in people if sum(p["steps"])/len(p["steps"]) > 9000]
print(av_abv9k)