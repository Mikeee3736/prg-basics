def f(amount_to_pay):
    amount_to_pay= int(amount_to_pay)
    rest=0
    if amount_to_pay %5 ==0:
            min_coin= amount_to_pay//5
    else:
        part= amount_to_pay//5
        rest= amount_to_pay % 5
        if rest %2 ==0:
            min_coin= part+ (rest//2)
        elif rest %2 !=0:
            part= part+ rest//2
            min_coin= part+ 1
    return min_coin

if __name__ == "__main__":
    print(f(23))
    # print(f(8))