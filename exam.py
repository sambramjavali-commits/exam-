import sys
def payments(name,liters,Price,costumers):
    total =liters * Price * costumers
    return total 
if __name__ == "__main__":
    name = (sys.argv[1])
    liters = int(sys.argv[2])
    Price=int(sys.argv[3])
    costumers =int(sys.argv[4])
    total = payments(name, liters, Price,costumers)
    print("name:",name)
    print("liters:",liters)
    print("price:",Price)
    print("costumers:",costumers)
    print("total amount",total)


