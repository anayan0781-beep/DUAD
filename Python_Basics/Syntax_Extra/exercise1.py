price = float(input("Ingrese el precio del producto: "))
if price < 100:
    discount_rate = 0.02
else:
    discount_rate = 0.10
final_price = price - (price * discount_rate)
print(f"Precio final: {final_price:.2f}")  