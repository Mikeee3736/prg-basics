def f(name):
    words_splitted= name.split()
    result=""

    for i in words_splitted:
        result= result+ i[0]
        
    return result

if __name__== '__main__':
    print(f("Hello World"))

