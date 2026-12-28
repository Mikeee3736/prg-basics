def f(thing_to_wash,extra_rinse,extra_spin):
    if thing_to_wash=="J":
        total=40 
    elif thing_to_wash=="U":
        total=70
    elif thing_to_wash=="S":
        total=20
    
    if extra_rinse== True:
        total= total+ 15

    if extra_spin==True:
        total= total+ 9

    return total

if __name__ == "__main__":
    print(f("U",False,True))
    print(f("J",True,True))
    print(f("S",False,False))