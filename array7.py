def delete_elements(arr,p):
    n=len(arr)

    for i in range(p,n-1):
        arr[i]=arr[i+1]

    arr[n-1]=0

    return arr