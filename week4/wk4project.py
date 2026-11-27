import csv
import io
import json

csv_data = """name,score1,score2,score3
James Omondi,85,90,78
Sandra Weru,72,,88
Patrick Njiru,91,87,94
Grace Achieng,60,bad data,70
Brian Kamau,55,48,62"""

def score_check(score):
    try:
        return int(score)
    except (ValueError, TypeError):
        return None

def average_of_valid(scores):
    valid_scores = [s for s in scores if s is not None]
    if not valid_scores:
        return None
    average = round(sum(valid_scores)/len(valid_scores), 1)
    return average

def letter_grade(avg):
    if avg is None:
        return "N/A"
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

f = io.StringIO(csv_data)
reader = csv.DictReader(f)

print("=" * 37)
print(f"{'NAME':<20} {'AVG':>5}  {'GRADE':>7}")
print("=" * 37)

results = []

for row in reader:
    scores = [
        score_check(row["score1"]),
        score_check(row["score2"]),
        score_check(row["score3"])
    ]

    avg = average_of_valid(scores)
    print(f"{row['name']:<20} | {avg :>5} | {letter_grade(avg) :>3}")

    results.append({
        "name": row['name'],
        "scores": [row["score1"], row["score2"], row["score3"]],
        "average": avg,
        "grade": letter_grade(avg)
    })

print(json.dumps(results, indent=2))