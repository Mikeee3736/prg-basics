def f(password):
    length= len(password)
    seen=""
    if length< 6:
        result= False
    elif length>= 6:
        result= True
        for char in password:
            if char in seen:
                result=False
            else:
                seen= seen+ char
    return result

if __name__ == "__main__":
    print(f("ax15"))
    print(f("book123"))
    print(f("A2water3"))