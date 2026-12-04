
with open('input.txt', 'r') as f:
    input_list = [x.replace('\n', '') for x in f.readlines()]


def inbounds(input_list, coords, length):
    if (coords[0] + length < len(input_list[0]) and
        coords[1] + length < len(input_list)
    ):
        return True
    return False


def square_check(input_list, start_coords, length):
    corner_three = (start_coords[0] + length, start_coords[1])
    corner_four = (start_coords[0] + length, start_coords[1] + length)
    if inbounds(input_list, start_coords, length):
        if input_list[corner_three[0]][corner_three[1]] == '#':
            if input_list[corner_four[0]][corner_four[1]] == '#':
                return True
    return False


def get_tree_positions(input_list):
    temp_list = []
    for row_index, row in enumerate(input_list):
        for col_index, pos in enumerate(row):
            if pos == '#':
                temp_list.append((row_index, col_index))
    return temp_list


def find_squares(input_list, tree_positions):
    temp_list = []

    # starting point
    for i, start_tree in enumerate(tree_positions):

        # Trees to check
        for cand_tree in tree_positions[i:]:
            if start_tree[0] == cand_tree[0] and start_tree[1] != cand_tree[1]:
                length = cand_tree[1] - start_tree[1]
                if square_check(input_list, start_tree, length):
                    print(f'{start_tree}, {length} is a square.')
                    temp_list.append((start_tree, length))

    return temp_list


print(input_list)
tree_positions = get_tree_positions(input_list)
squares = find_squares(input_list, tree_positions)
print(squares)
print(f'Total tree squares: {len(squares)}')
