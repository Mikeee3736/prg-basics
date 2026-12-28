def f(a,b):
    a=int(a)
    b=int(b)
    sum=0
    for i in range(a,b+1):
        i=int(i)
        if i>=10 and i<100:
            sum=sum+i
    
    return sum

if __name__ == "__main__":
    print(f(98,105))
   # print(f(0))