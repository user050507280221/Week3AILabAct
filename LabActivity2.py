students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]

def check_fast_lane(minutes_left, items, teacher_pass):
    if teacher_pass:
        return "Fast lane approved"
    
    if minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return f"Use regular line. You have {minutes_left} minutes left."


approved_counter = 0

for student in students_in_line:
    name = student["name"]
    minutes = student["minutes_left"]
    items = student["items"]
    t_pass = student["teacher_pass"]
    
    result = check_fast_lane(minutes, items, t_pass)
    print(f"{name}: {result}")
    
    if "approved" in result:
        approved_counter += 1

print(f"Total students approved for the fast lane: {approved_counter}")
