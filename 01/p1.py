
with open('input.txt', 'r') as f:
    input_list = [x.replace('\n', '') for x in f.readlines()]


def count_elements(input_list):
    temp_dict = {}
    for item in input_list:
        if item not in temp_dict:
            temp_dict[item] = 0
        temp_dict[item] += 1
    return temp_dict


def quantity(count): 
    return count[1]


id_counter = count_elements(input_list)


top_three = []
for id, count in id_counter.items():
    if len(top_three) < 3: ## Add first three elements to start the list
        top_three.append((id, count))
    else:
        print(top_three)
        print(f'ID: {id}, Count: {count}')
        replaced = False

        ## Compare each item with current top 3
        for index, (top_item, top_value) in enumerate(top_three[:-1], start = 0):
            if not replaced:
                if count > top_value:
                    print(f'Removing {top_three[2]}, adding {id}')

                    ## If a value is higher, insert it before the lower value, delete the last item in the list
                    top_three.insert(index, (id, count))
                    top_three.remove(top_three[-1])
                    replaced = True

    ## Sort the list of tuples by the second value
    top_three = sorted(top_three, key = quantity, reverse = True)


total = 1
for x in top_three:
    total *= int(x[0])

print(id_counter)
print(top_three)
print(f'Answer: {total}')
