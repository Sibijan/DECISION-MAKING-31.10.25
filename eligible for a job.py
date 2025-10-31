a=int(input("ENTER YOUR AGE:"))
b=int(input("ENTER YOUR EXPERIENCE:"))

if a>=18:
    if b!=0:
        print("you are eligible for ths job")
    else:
        print("you don't have any exprience!")
else:
    print("you are not eligible for this job")
