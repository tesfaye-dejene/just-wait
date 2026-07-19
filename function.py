
def happy_birthdauy(name):
    print(f"happy berth day to {name}")
    print("yo are old")
    print("happy birth day")


happy_birthdauy("Tesfaye")
happy_birthdauy("Abebe")

def add(x,y):
    z=x+y
    return z
def sub(x,y):
    z=x-y
    return z

print(add(2,3))
print(sub(2,3))




def net_price(list_price,discount=0,tax=0.5):
    return list_price*(1-discount)*(1+tax)
print(net_price(100,0.1,0.2))


import time
def count(start,end):
    for x in range(start,end):
        print(x)
        time.sleep(1)
    print("Done")

count(1,10)

    
