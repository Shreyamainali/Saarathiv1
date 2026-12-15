names= ["ram","SITA", "hari"]
clean= [ n.strip().title()for n in names]
text_qty= ["12", "5", "30"]
qty= [int(q)for q in text_qty]
squares = [n** 2 for n in range(1,6)]
print (clean, qty, squares)