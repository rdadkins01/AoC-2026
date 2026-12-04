
## I think a more efficient way of doing this, and how I've done similar puzzles in the past
## is to compare directly against the original list at the exact coordinates
## insted of looping through the tree list for every tree.

with open('input.txt', 'r') as f:
    input_list = [x.replace('\n', '') for x in f.readlines()]


def get_square(start_coords, cand_cooords):
    print(start_coords, cand_cooords)

    side_length = (abs(start_coords[0] - cand_cooords[0]), abs(start_coords[1] - cand_cooords[1]))
    print(f'Side Length: {side_length}')
    if side_length[0] != 0:
        corner_two = (start_coords[0] + side_length[0], start_coords[1] + side_length[1])
        corner_three = (start_coords[0] - side_length[1], start_coords[1] + side_length[0])
        corner_four = (corner_three[0] + side_length[0], corner_three[1] + side_length[1])
        return [start_coords, corner_two, corner_three, corner_four]

    # Check for when x value is 0. Coords match wil change.
    corner_two = (start_coords[0], start_coords[1] + side_length[1])
    corner_three = (start_coords[0] + side_length[1], start_coords[1])
    corner_four = (start_coords[0] + side_length[1], start_coords[1] + side_length[1])
    return [start_coords, corner_two, corner_three, corner_four]



def valid_square_trees(square_coords, tree_positions):

    # sets don't allow duplicates, if the length of list doesn't match length of set, return False
    if len(square_coords) != len(set(square_coords)):
        return False
    for location in square_coords:
        print(location)
        if location not in tree_positions:
            return False
    return True


def get_tree_positions(input_list):
    temp_list = []
    for row_index, row in enumerate(input_list):
        for col_index, pos in enumerate(row):
            if pos == '#':
                temp_list.append((row_index, col_index))
    return temp_list


def find_squares(tree_positions):
    temp_list = []

    # starting point
    for i, start_tree in enumerate(tree_positions):

        # Trees to check
        for cand_tree in tree_positions[i+1:]:
            square_coords = get_square(start_tree, cand_tree)
            if valid_square_trees(square_coords, tree_positions):
                print(f'Square found: {square_coords}')
                if sorted(square_coords) not in temp_list:
                    temp_list.append(sorted(square_coords))

    return temp_list


print(input_list)
tree_positions = get_tree_positions(input_list)
squares = find_squares(tree_positions)
print(f'Tree positions: {tree_positions}')
print(f'Squares: {squares}')
print(f'Total tree squares: {len(squares)}')
