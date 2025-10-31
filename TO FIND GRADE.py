mark=int(input("ENTER YOUR MARK:"))

if mark>90 and mark<=100:
    print("GRADE A")
elif mark>80 and mark<=90:
    print("GRADE B")
elif mark>60 and mark<=80:
    print("GRADE C")
elif mark>40 and mark<=60:
    print("GRADE D")
else:
    print("FAIL")
