def f(number, even):
    number= str(number)
    sum=0
    if even== True:
        for i in number:
            digit= int(i)

            if (digit%2)==0:
                sum=sum+digit
                
    if even== False:
        for i in number:
            digit= int(i)
            if(digit%2)!=0:
                sum=sum+digit     
    return sum            

if __name__== '__main__':
    print(f(3124,True))