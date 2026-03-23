
head_count = 5

bill_amount = 237

individual_split = bill_amount / head_count

percentage = 8

gst = (percentage/100)*bill_amount

bill_amount = bill_amount+gst

individual_split = bill_amount / head_count

print(individual_split)
