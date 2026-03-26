Cost_Price = float(input("Please Enter The Cost Price of the Product:"))
Selling_Price = float(input("Please Enter The Selling Price of the Product:"))
if (Selling_Price > Cost_Price):
    amout = Selling_Price - Cost_Price
    print("Total Profit= {0}".format(amout))
else: print("No Profit!!!!")