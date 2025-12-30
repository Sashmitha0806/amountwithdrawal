def denom_calc(acc,amt):
  bal=acc-amt
  if bal>0:
    print("Withdrawal successful!")
    print("The denominations are:")
    currency=[2000,500,100]
    for i in currency:
        notes=amt//i
        amt%=i
        if notes!=0:
          print(i,"*",notes)
    print("The balance amount is ", bal)
  else:
    print("Insufficent amount!")
def corr_amt(amt):
   if amt%100!=0:
     amt=int(input("Kindly enter the correct denomination amount:"))
     denom_calc(acc,amt)
   else:
    denom_calc(acc,amt)


acc=int(input("Enter the balance amount in bank:"))
amt=int(input("Enter the withdrawal amount:"))
corr_amt(amt)

