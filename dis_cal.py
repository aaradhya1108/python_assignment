Amount = int(input("Enter the amount:"))
discount = int(input("Enter the discount percentage:"))
final_amount = Amount - (Amount * discount / 100)
print("The final amount after discount is:", final_amount)
