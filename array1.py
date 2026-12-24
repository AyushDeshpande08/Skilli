def find_digits(n,k):
    freq={}

    for digit in str(n):
        digit=int(digit)
        freq[digit]=freq.get(digit,0)+1

    result=[]

    for digit in range(10):
        if freq.get(digit,0)>=k:
            result.append(digit)

    return result
