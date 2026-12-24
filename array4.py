def left_shift(arr,K):
    n=len(arr)
    result = [0]*n

    for i in range (n):
        if i >= K:
            result[i-K] = arr[i]

    return result