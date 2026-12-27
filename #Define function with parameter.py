#Define function with parameter

def vat_calculator(amount):
    vat = amount * 0.15
    total_price = amount + vat
    return total_price
print (f"Total price including VAT is: {vat_calculator(200)}")

#Call our function
vat_calculator(100) 
vat_calculator(250)