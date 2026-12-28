def f(a,b):
    a=int(a)
    b=int(b)
    total=0
    previous=0
    current=1
    while previous<=b:
        if previous>=a:
            total= total+previous
        next_number= previous+current
        previous=current
        current= next_number

    return total


if __name__ == "__main__":
    print(f(1,5))