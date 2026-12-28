def f(x,y):
    remainder= x%y
    remainder= hex(remainder)
    return remainder

if __name__ == "__main__":
    print(f(118,20))
    print(f(210,100))