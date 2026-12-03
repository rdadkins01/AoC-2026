
with open('input.txt', 'r') as f:
    input_list = f.read()

pattern = "roygbv"
current_pos = 0
distance = 0

for index, waypoint in enumerate(input_list):
    waypoint_pos = pattern.find(waypoint)
    if waypoint_pos > current_pos:
        distance += waypoint_pos - current_pos
    elif waypoint_pos == index:
        distance += len(pattern)
    else:
        distance += len(pattern[current_pos:]) + waypoint_pos
    current_pos = waypoint_pos


print(f'Distance traveled: {distance}')
