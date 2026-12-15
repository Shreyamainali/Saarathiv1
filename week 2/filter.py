orders= [450, 1200, 300, 1200, 800]
big_with_vat= [round(o *1.13) for o in orders if o >=500 ]
print (big_with_vat)

emails= [ "SITA@gmail.com", "", "ram11@ktm.np"]
clean= [e.lower()for e in emails if "@"in e]
print(clean)