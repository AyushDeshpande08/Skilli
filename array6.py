def insert_zero(arr):
    n=len(arr)
    result =[]

    for x in arr:
        result.append(x)
        result.append(0)

    return result[:n]
    