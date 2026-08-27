total_units = int(input("Enter the total units consumed: "))
per_unit_cost = 11
gst = 12
total_cost = total_units * per_unit_cost
gst_amount = total_cost * gst / 100
final_amount = total_cost + gst_amount
print("Total cost before GST: ", total_cost)    
print("GST amount: ", gst_amount)
print("Final amount to be paid: ", final_amount)
