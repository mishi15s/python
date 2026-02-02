amount=int(input("Enter an amount :"))
notes500=amount//500
amount=amount%500
notes200=amount//200
amount=amount%200
notes100=amount//100
amount=amount%100
print("No. of ₹500 notes :",notes500)
print("No. of ₹200 notes :",notes200)
print("No. of ₹100 notes :",notes100)