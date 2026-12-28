def f(n1,n2,n3):
    if n1!=n2 and n2!=n3 and n3!=n1:
        result=True
        return result
    else: 
        result= False
        return result

if __name__== '__main__':
    print(f(7,7,7))