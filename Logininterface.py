u = input()
p = input()

if u == "admin" and p == "password123":
    print("Login successful")

elif u == "admin" or p == "password123": 
    print("Check username or password") 

else: print("Invalid credentials")
