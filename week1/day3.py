# SESSION REPORT

exercises = 6
sets_per_exercise = 4
reps_per_set = 10
average_weight_per_rep = 60
session_duration_minutes = 45

Total_sets = exercises * sets_per_exercise
Total_reps = Total_sets * reps_per_set
Total_weight_lifted = Total_reps * average_weight_per_rep
reps_per_minute = Total_reps // session_duration_minutes

#SESSION SUMMARY

print(f"Total sets: {Total_sets}")
print(f"Total reps: {Total_reps}")
print(f"Total weight lifted: {Total_weight_lifted} kgs")
print(f"Reps per minute: {reps_per_minute}")
print(f"Exceeded 10,000 kgs lifted: {Total_weight_lifted > 10000}")