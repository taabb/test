print("Привет мир!")

def sayHello(name):
    print(f"Привет {name}")


def getName():
    name = input("Введите ваше имя:")
    return name



name = getName()
sayHello(name)

print(name)

def summa(num1, num2):
    return num1 + num2