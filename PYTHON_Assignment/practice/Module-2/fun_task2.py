def account_opening():
    ac_no=input("Enter Account Number:")
    name=input("Enter Account Holder Name:")
    ac_type=input("Enter Account Type:")
    print("Account Opened Successfully!")
    return ac_no,name,ac_type

def deposite(bal):
    amount=int(input("Enter Deposit Amount: "))
    if amount>=2000:
        bal=bal+amount
        print("Deposit Successfully!")
    else:
        print("Minimum Deposit is in 2000")
    return bel

def withdrawal(bal):
    amount=int(input("Enter Withdrawal Amount: "))

    if amount<=bal:
        bal=bal-amount
        print("Withdrawal Successfully!")
    else:
        print("No belnce")
    return bal

def statment(ac_no,name,ac_type,bel):
    print("Account Number:",ac_no)
    print("Account Holder:",name)
    print("Account Type:",ac_type)
    print("Balance:",bal)