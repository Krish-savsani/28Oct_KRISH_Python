def signup():
    username=input("Enter an Uesrnsme:")
    password=input("Enter an Password:")
    print("Signup succesfully!")
    return username,password
    
def signin(unm,pas):
    username=input("Enter your Uesrnsme:")
    password=input("Enter your Password:")

    if username==unm and password==pas:
        print("Login succesfully!")
    else:
        print("Error!Invalid Username or Password")

unm,pas=signup()

signin(unm,pas)