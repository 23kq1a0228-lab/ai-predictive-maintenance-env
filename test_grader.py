from graders.grader_easy import grade_easy
from graders.grader_medium import grade_medium
from graders.grader_hard import grade_hard

print(grade_easy("shutdown", {}))   # 1.0
print(grade_easy("do_nothing", {})) # 0.0

print(grade_medium("schedule_maintenance", {}))  # 1.0
print(grade_medium("reduce_load", {}))  # 0.5
print(grade_medium("shutdown", {}))  # 0.3

print(grade_hard("schedule_maintenance", {"temperature": 80, "vibration": 0.6}))  # 1.0
print(grade_hard("do_nothing", {"temperature": 80, "vibration": 0.6}))  # 0.0
print(grade_hard("schedule_maintenance", {"temperature": 70, "vibration": 0.4}))  # 0.2
