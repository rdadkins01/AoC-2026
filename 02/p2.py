
with open('input.txt', 'r') as f:
    input_list = f.read()


def sort_input(sort_order, input_list):
    new_order = ""
    for value in sort_order:
        for item in input_list:
            if value == item:
                new_order += item
    return new_order


def calculate_distance(input_list, pattern):
    distance = 0
    current_pos = 0
    for index, waypoint in enumerate(input_list):
        waypoint_pos = pattern.find(waypoint)
        if waypoint_pos > current_pos:
            distance += waypoint_pos - current_pos
        elif waypoint_pos == index:
            distance += len(pattern)
        else:
            distance += len(pattern[current_pos:]) + waypoint_pos
        current_pos = waypoint_pos

    return distance


pattern = 'roygbv'
sort_order = 'rvbgyo'
sorted_input = sort_input(sort_order, input_list)
distance = calculate_distance(sorted_input, pattern)
print(f'Distance traveled: {distance}')
