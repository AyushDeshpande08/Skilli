def right_Shift(arr,K):
    n=len(arr)
    result =[0]*n

    for i in range(n):
        if i+ K < n:
            result[i+K]=arr[i]

    return result