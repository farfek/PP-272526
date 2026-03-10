def Add(numbers):

    if numbers == "":
        return 0
    numbers = numbers.replace("\n", ",")
    num_splitted = numbers.split(',')

    if len(num_splitted) == 1:
        return int(num_splitted[0])
    print(num_splitted)

    sum_total = 0
    for i in num_splitted:

        if not i.isdigit():
            raise ValueError("Error")

        if i == "":
            raise ValueError("Error")

        sum_total += int(i)
    return sum_total