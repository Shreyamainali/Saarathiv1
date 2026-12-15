marks= [45,82, 91, 34]
result= ["pass" if m>= 40 else "fail" for m in marks]
print (result)

capped = [m if m <= 90 else 90 for m in marks]
print(capped)