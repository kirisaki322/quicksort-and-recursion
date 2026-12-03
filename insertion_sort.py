def insertion_sort(items):
    result = list(items)
    for index in range(1, len(result)):
        value = result[index]
        position = index
        while position > 0 and value < result[position - 1]:
            result[position] = result[position - 1]
            position -= 1
        result[position] = value
    return result
