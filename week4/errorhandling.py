

def safe_log_entry(data):
        try:
            step_list = [item["steps"] for item in data if "steps" in item]
            water = [item["water"] for item in data if "water" in item]
            protocol = [item["protocol"] for item in data if "protocol" in item]
            print(f"steps are {step_list}")
            print(f"water glasses: {water}")
            print(f"water glasses: {protocol}")

        except (TypeError, ValueError, KeyError):
            print(f"Entry mismatch values skipped")

entries = [
    {"steps": "9200", "water": 8,   "protocol": "OMAD"},
    {"steps": "bad",  "water": 7,   "protocol": "2MAD"},
    {"steps": "8800", "protocol": "OMAD"},
    {"steps": "11000","water": 9},
]

safe_log_entry(entries)