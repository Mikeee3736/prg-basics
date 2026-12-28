def f(name):
    result= name[0]
    
    for i in range(1,len(name)):
        if name[i]==" ":
            result= result+ name[i+1]
        i=i+1
    return result
    
    # # storage=""
    # result=name.find("e")
    # return result
    # storage= storage+ letter
    # if letter==" ":
    # result= result+ storage[-2:]

    # return result

if __name__ == "__main__":
    print(f("Internet of Things"))
    print(f("For Your information"))
    print(f("Pyhton"))
