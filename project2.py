print("Welcome to the Tip Calculator!")
bill = float(input("What was the total bill?"))
tip = int(input("How much tip would you like to give? 10 12 15"))
people = int(input("How many people to split the bill ?"))
bill_as_per = tip/100
total_tip_amount = bill * bill_as_per
total_bill = bill + total_tip_amount
bill_per_person = total_bill/people
final_amount = round(bill_per_person,2)
print(final_amount)