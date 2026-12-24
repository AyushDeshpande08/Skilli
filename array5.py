def insert_element(arr,x,p):
    n=len(arr)

    for i in range(n-1,p,-1):
        arr[i]=arr[i-1]

    arr[p]=x

    return arr