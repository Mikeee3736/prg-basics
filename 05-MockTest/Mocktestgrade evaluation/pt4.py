def f(n):
    n= int(n)
    sum=""
    for i in range(0,n):
        sum = sum+ "*/"
    return sum[:-1]

if __name__ == "__main__":
    print(f(4))
    print(f(0))