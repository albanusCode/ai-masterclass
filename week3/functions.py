
def day_report(steps, water, protocol):
    print("------DAILY REPORT------")
    print(f"Steps : {steps}")
    print(f"Water : {water}")
    print(f"Protocol : {protocol}")

def hit_goal(steps):
    return steps >= 8000

stepscount = int(input("\nEnter your steps count today \n"))

day_report(stepscount, "6 glasses", "OMAD")

goal_status = hit_goal(stepscount)

if goal_status:
    print("GOAL HIT!")
else:
    print("GOAL MISSED!")
