name = input("Enter a customer name: ")
count = 0
subtotal = 0

while True:
    product_name = str(input("Enter a product name(or 'done' to finish): "))
    if product_name == 'done':
        break
    product_price = int(input("Enter a price: "))
    count += 1
    subtotal += product_price

if(subtotal < 3000):
    discount_text = 'No discount'
    discount_price = 0
elif(subtotal >= 3000 and subtotal < 7000):
    discount_text = '5 percent of discount'
    discount_price = 0.05 * subtotal
else:
    discount_text = '15 percent of discount'
    discount_price = 0.15 * subtotal
total = subtotal - discount_price

print("Customer: " + name.upper())
print("Items: " + str(count))
print("Subtotal: " + str((float(subtotal))) + " KZT")
print("-" * 30)
print("Discount tier:", (discount_text))
print("Discount:", str((float(discount_price))))
print("Total:", str(float((total))))

print("Name uppercase:", name.upper())
print("Name lowercase:", name.lower())
print("Name length:", len(name))
if(len(name) > 5):
    print("Long name")
else:
    print("Short name")
