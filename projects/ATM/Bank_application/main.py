## Creating tables
# accounts_table={acount:password}
#Users_table={account:[amount,name,email]}
accounts_table = {1234:456,1235:457}
users_table={1234:[1000,'likhitha','likhi@1325.com'],1235:[500,'joshi','joshi25@gmail.com']}
#functions
def login(username:int,password:int):
    ##print("Login Page")
    #checking the account in account table or not
    if username in accounts_table:
        #checking the password
        if password==accounts_table[username]:
            print("login successfull")
            return True
        else:
            print("check with your credentials")
            return False
    else:
        print("user Not Found")
#withdraw function
def withdraw(account:int,withdraw_amount:int):
    #print("Withdraw page")
    #checking acc in users or not
    if account in users_table:
         amount=users_table[account][0]
         #checking amount is sufficent or not
         if amount>=withdraw_amount:
              users_table[account][0]-=withdraw_amount
              print(f"{withdraw_amount} withdraw successful and current balance is:{users_table[account][0]}")
         else:
              print("Insufficient amount in your account")
    else:
         print("user not found")
#deposit finction
def deposit(account:int,deposit_amount:int):
    #print("Deposit page")
    if account in users_table:
         if deposit_amount >0:
            users_table[account][0]+=deposit_amount
            print(f"{deposit_amount} deposit successful and current balance is:{users_table[account][0]}")
         else:
              print("Check with your deposit amount")
    else:
         print("user not found")
#transfer function
def transfer(sender:int,reciver:int,transfer_ammount:int):
    #print("transfer page")
    #checking that sender and reciver present in users table or not
    if sender in users_table and reciver in users_table:
         if transfer_ammount<=users_table[sender][0]:
              users_table[sender][0]-=transfer_ammount
              users_table[reciver][0]+=transfer_ammount
              print(f"{transfer_ammount} transfer successful and current balance is:{users_table[sender][0]}")
         else:
              print("Insufficent balance in your account")
    else:
         print("User not found")
#ministatement
def mini_statement(account:int):
    print("mini_statement Page development under processing")
#blance enquiry function defination
def blance_enquiry(account:int):
     if account in users_table:
          print(f"Current blance is:{users_table[account][0]}")
     else:
        print("user not found")

#logout function
def logout():
    print("Logout successfully")
    exit()
#main
if __name__ == "__main__":
    print("Welcome to the bank")
    username=int(input("Enter your account number:"))
    password=int(input("Enter your password :"))
    login_val=login(username=username,password=password)
    while login_val:
        operations=("1.withdraw \n",
                        "2. deposit \n",
                        "3.transfer \n",
                        "4. ministatement \n",
                        "5.Blance enquiry \n"
                        "6.logout \n")
        print(*operations)
        choice=int(input("select your operation"))
        if choice==1:
                withdraw(account=username,withdraw_amount=int(input("Enter withdraw amount")))
        elif choice==2:
                deposit(account=username,deposit_amount=int(input("Enter deposit amount")))
        elif choice==3:
                transfer(sender=username,reciver=int(input("enter the account number")),transfer_ammount=int(input("enter transfer amount")))
        elif choice==4:
                mini_statement(account=username)
        elif choice==5:
                blance_enquiry(account=username)
        elif choice==6:
                logout()
        else:
                print("Select your operation in Between 1 to 5 ")