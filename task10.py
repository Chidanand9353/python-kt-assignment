total = 0
error_count = 0
warning_count = 0

errors = {}

with open("task010.txt", "r") as file:

    for line in file:

        line = line.strip()

        if line:
            total += 1

        if "ERROR" in line:

            error_count += 1

            message = line.split("ERROR", 1)[1].strip()

            if message in errors:
                errors[message] += 1
            else:
                errors[message] = 1

        elif "WARNING" in line:
            warning_count += 1


print("Total log entries:", total)
print("Total ERROR messages:", error_count)
print("Total WARNING messages:", warning_count)

if errors:
    most_frequent = max(errors, key=errors.get)
    print("Most frequent error:", most_frequent)