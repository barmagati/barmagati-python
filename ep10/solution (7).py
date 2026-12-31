tasks = ["اشتري عيش", "راجع الدرس", "اكتب تمرين"]

tasks.append("شوف فيديو")
tasks.insert(0, "صحي الصبح")
tasks.remove("راجع الدرس")
removed = tasks.pop(1)
print("اتشال:", removed)

print("العدد:", len(tasks))
for i, task in enumerate(tasks, 1):
    print(f"{i}. {task}")

copy = tasks[:]
copy.append("مهمة في النسخة")
print("الأصل:", tasks)
print("النسخة:", copy)
print("الأصل ما اتغيرش:", "مهمة في النسخة" not in tasks)
