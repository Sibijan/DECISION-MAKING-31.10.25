mark=int(input("enter your mark:"))
attendance=int(input("enter your attendance:"))
if mark>=85:
    if attendance>=90:
        print("you are eligible for a scholarship")
    else:
        print("your mark is ok but low attendance")
else:
    print("you are not eligible for the scholarship")
