def f(student1,student2):
    student1=str(student1)
    student2=str(student2)
    passing_three_student1=student1.count("3")
    passing_four_student1=student1.count("4")
    passing_five_student1=student1.count("5")
    passing_total_student1= passing_three_student1+passing_four_student1+passing_five_student1
    passing_three_student2=student2.count("3")
    passing_four_student2=student2.count("4")
    passing_five_student2=student2.count("5")
    passing_total_student2= passing_three_student2+passing_four_student2+passing_five_student2
    if passing_total_student1>passing_total_student2:
        result= 1
    if passing_total_student1==passing_total_student2:
        result=0
    if passing_total_student1<passing_total_student2:
        result=2
    return result

if __name__ == "__main__":
    print(f("3,4,5","4,3"))
    print(f("3,2,5","5,5,2,5"))
    print(f("3,2,5,2,2","4,4"))