temp=int(input("enter your temperature:"))

if temp>=80:
    print("HOT")
elif temp >=50 and temp<80:
    print("WARM")
elif temp>=30 and temp<50:
    print("COOL")
elif temp>=10 and temp<=30:
    print("COLD")
    
