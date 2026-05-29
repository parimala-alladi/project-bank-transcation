while True:
    acc_bal=100000
    pwd=1234
    card=input("insert a card:")
    if card=="c":
        print("welcome parimala")
        password=int(input("enter password:"))
        if password==1234:
            operation=int(input("options: 1.Balance enquiry\n2.withdraw"))
            if operation==1:
                      print("account balance is 100000")
            elif operation==2:
                     amount=int(input("enter amount:"))
                     print("remaining amount is",acc_bal-amount)
        else:
            print("invalid password")
    else:
        print("invalid card")
    
            
                     
         
