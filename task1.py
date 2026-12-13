#task1

password = (input("Enter your password"))

if len(password) < 6:
    print("Weak passsword ")

elif len(password) <= 10:
    print("Medium password")
       
else: 
    print("Strong password")