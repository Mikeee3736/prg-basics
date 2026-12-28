def f(amount_to_pay):
    result=0
    amount_of_fives=amount_to_pay//5
    
    if amount_to_pay%5==0:
        result= result+ amount_of_fives
        return result
    elif amount_to_pay%5!=0:
        amount_of_two=(amount_to_pay- amount_of_fives*5)//2
        result= result+ amount_of_fives+ amount_of_two
        rest= amount_to_pay- amount_of_fives*5- amount_of_two*2
        if rest==0:
            return result
        elif rest>0:
            amount_of_one= rest//1
            amount_of_one= (amount_to_pay- amount_of_fives*5- amount_of_two*2)//1
            return amount_of_fives+ amount_of_two+ amount_of_one
    
if __name__== '__main__':
    print(f(8))    


    