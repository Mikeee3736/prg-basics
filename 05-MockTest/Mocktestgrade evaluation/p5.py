def f(binary_number):
    binary_number= str(binary_number)
    for i in binary_number:
        if i!= "0" and i!= "1":
            result = False
            return result
    else:
        result= True
        return result


if __name__== '__main__':
    print(f("0101111111000000101010010101010"))