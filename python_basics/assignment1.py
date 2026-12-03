totalmoney = 50
itemprice = 15
tax = 0.3
totalprice = itemprice * tax
itemTotalPrice = totalprice + itemprice
# print(totalprice)
# print(itemTotalPrice)
moneyleft = totalmoney - itemTotalPrice
print(f"Money left is ${moneyleft}")