import sys
def payments(name,liters,price):
    total =liters * price
    return total
if __name__ == "__main__":
    name = (sys.argv[1])
    liters = int(sys.argv[2])
    price = int(sys.argv[3])
    total = payments(name, liters, price)
    print("name:",name)
    print("liters:",liters)
    print("price:",price)
    print("total amount",total)



