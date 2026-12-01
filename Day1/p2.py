ids = {}

with open("Data/input1.txt", 'r') as f:
    for line in f:
        key = int(line.strip('\n'))
        if key in ids:
            ids[key] += 1
        else:
            ids[key] = 1
    first = second = third = float('inf')
    first_id = second_id = third_id = 0
    for key,value in ids.items():
        if value < first:
            third = second
            third_id = second_id
            second = first
            second_id = first_id
            first = value
            first_id = key            
        elif value < second:
            third = second
            third_id = second_id
            second = value
            second_id = key
        elif value < third:
            third = value
            third_id = key
    print(first_id,second_id,third_id)
    print(first_id*second_id*third_id)