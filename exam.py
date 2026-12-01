def payments(name,liters,price):
    total =liters * price
    return total
if __name__ == "__main__":
    name = input("enter name:")
    liters = int(input("enetr milk in liters:"))
    price = int(input("enter the price:"))
    total = payments(name, liters, price)
    print("name:",name)
    print("liters:",liters)
    print("price:",price)
    print("total amount",total)



