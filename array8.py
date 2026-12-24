def delete_occurrences(arr,x):
    result=[]

    for num in arr:
        if num !=x:
            result.append(num)

    while len(result) < len(arr):
        result.append(0)

    return result