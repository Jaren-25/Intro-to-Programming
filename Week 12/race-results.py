
# max = -1
# name = ""
# time = 0

# with open("race-results.txt") as f:
#     for i in f:
#         #i.strip()
#         #i.split(",")
#         name = i[0]
#         time = int(i[1])

race_results = [
    ["Charlie", 13.02],
    ["Fiona", 11.68],
    ["Alice", 12.45],
    ["Diana", 11.75],
    ["Bob", 11.89],
    ["Ethan", 12.10]
]

fastest_runner = ""
fastest_time = 1000
total_time = 0

for result in race_results:
    runner = result[0]
    time = result[1]
    total_time += time

    if time < fastest_time:
        fastest_time = time
        fastest_runner = runner

print(f"Fastest runner: {fastest_runner} ({fastest_time})")