import math

# find 3 most common ids in a list of ids, multiply them and return value
with open("ids_list.txt") as f:
    # intial idea, create a reverse index from number of occurances to id
    ids_to_occurances = {}
    occurances_to_ids = {}
    # print for debugging purposes
    # print(f.read())

    for line in f:
        l = int(line.strip())
        # each line is an id, count number of occurances for id
        existing_value = ids_to_occurances.setdefault(l, 1)
        if existing_value:
            ids_to_occurances[l] = existing_value + 1
    
    # reverse map to occurances -> ids
    for key, value in ids_to_occurances.items():
        existing_value = occurances_to_ids.setdefault(value, [key])
        if existing_value and key not in existing_value:
            existing_value.append(key)
            occurances_to_ids[value] = existing_value

    # get 3 most occuring ids
    key_value_pairs = sorted(occurances_to_ids.items(), reverse=True) # highest occurances to lowest
    x = len(key_value_pairs[0][1])
    # print(key_value_pairs)
    if x >= 3:
        ids = key_value_pairs[0][1]
        rel_ids = list(ids[0:2])
        product = math.prod(rel_ids)
        print(f"The three most occuring ids are: {rel_ids[0]}, {rel_ids[1]}, {rel_ids[2]} \n")
        print(f"The product of the ids is: {product}")

    if x < 3:
        ids1 = key_value_pairs[0][1]
        rel_ids1 = list(ids1[0:x])
        x = 3 - x
        ids2 = key_value_pairs[1][1]
        if len(ids2) >= x:
            rel_ids2 = list(ids2[0:x])
            rel_ids1.extend(rel_ids2)
            print(rel_ids1)
            product = math.prod(rel_ids1)
            print(f"The three most occuring ids are: {rel_ids1[0]}, {rel_ids1[1]}, {rel_ids1[2]} \n")
            print(f"The product of the ids is: {product}")
        if len(ids2) < x:
            rel_ids1.extend(ids2)
            rel_ids1.append(key_value_pairs[2][1][0]) # at the point one of the 3 most occuring ids is unnaccounted for
            product = math.prod(rel_ids1)
            print(f"The three most occuring ids are: {rel_ids1[0]}, {rel_ids1[1]}, {rel_ids1[2]} \n")
            print(f"The product of the ids is: {product}")
    # print(key_value_pairs[0]) # for debugging
    # print(key_value_pairs[1]) # for debugging
    # print(key_value_pairs[2]) # for debugging
    

